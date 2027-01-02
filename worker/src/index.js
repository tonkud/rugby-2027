// Alertes « 1 h avant le match ». Aucun secret à configurer : la paire de clés Web Push (VAPID)
// est créée au premier appel et ne quitte jamais ce service.
// Données gardées par téléphone : adresse d'envoi fournie par l'iPhone, ses clés de chiffrement, matchs cochés, équipes suivies.
import { DurableObject } from 'cloudflare:workers';

const AVANT = 60, TROP_TARD = 30, MAX_TEL = 300, MAX_MATCHS = 150, MIN = 60000;
const HOTES = /^(web\.push\.apple\.com|fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|[a-z0-9-]+\.notify\.windows\.com)$/;
// Deux apps, un seul service : les adresses qui commencent par /tennis ont leur propre base (téléphones, cloches, clés).
const APPS = {
  rugby: { hub: 'hub', url: env => env.DATA_URL, emoji: '🏉', debut: 'Coup d’envoi', page: '/rugby-2027/' },
  tennis: { hub: 'hub-tennis', url: env => env.DATA_URL_TENNIS || 'https://tonkud.github.io/tennis-2027/data.json', emoji: '🎾', debut: 'Début prévu', page: '/tennis-2027/' }
};
const enc = new TextEncoder();
const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const un64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
const cat = (...a) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length } return o };
const json = (o, status, h) => new Response(JSON.stringify(o), { status: status || 200, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...h } });

export default {
  async fetch(req, env) {
    const cors = { 'access-control-allow-origin': env.SITE, 'access-control-allow-methods': 'GET,POST', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '86400', vary: 'origin' };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    const brut = new URL(req.url).pathname, app = brut === '/tennis' || brut.startsWith('/tennis/') ? 'tennis' : 'rugby', path = app === 'tennis' ? brut.slice(7) || '/' : brut, o = req.headers.get('origin');
    if (path === '/') return json({ service: app === 'tennis' ? 'Alertes Tennis 2027' : 'Alertes Rugby 2027', etat: 'ok' }, 200, cors);
    if (req.method === 'POST' && o !== env.SITE) return json({ erreur: 'origine refusée' }, 403, cors);
    if (+req.headers.get('content-length') > 4000) return json({ erreur: 'trop long' }, 413, cors);
    try {
      const hub = env.HUB.get(env.HUB.idFromName(APPS[app].hub));
      const r = await hub.appel(path, req.method === 'POST' ? await req.json() : null, app);
      return json(r.corps, r.status, cors);
    } catch (e) { console.error(path, String(e)); return json({ erreur: 'requête illisible' }, 400, cors) }
  },
  // Une panne de l'une des deux apps ne doit pas bloquer l'autre.
  async scheduled(_, env) { await Promise.allSettled(Object.keys(APPS).map(a => env.HUB.get(env.HUB.idFromName(APPS[a].hub)).tic(a))) }
};

export class Hub extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env); this.sql = ctx.storage.sql; this.jwt = {}; this.app = APPS.rugby;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS tel(ep TEXT PRIMARY KEY,p TEXT NOT NULL,a TEXT NOT NULL,vu INTEGER,essai INTEGER DEFAULT 0);
      CREATE TABLE IF NOT EXISTS cloche(ep TEXT,m TEXT,envoye TEXT,PRIMARY KEY(ep,m));CREATE INDEX IF NOT EXISTS im ON cloche(m);
      CREATE TABLE IF NOT EXISTS equipe(ep TEXT,e TEXT,PRIMARY KEY(ep,e));CREATE INDEX IF NOT EXISTS ie ON equipe(e);
      CREATE TABLE IF NOT EXISTS sauf(ep TEXT,m TEXT,PRIMARY KEY(ep,m));
      CREATE TABLE IF NOT EXISTS envoi(ep TEXT,m TEXT,t TEXT,PRIMARY KEY(ep,m));`);
    // equipe : tous les matchs d'une équipe ; sauf : match décoché malgré l'équipe suivie ; envoi : alerte déjà partie, pour cet horaire.
  }

  // Chaînes confirmées seulement (« ? » final : à confirmer, « ~ » : une partie des matchs).
  tele(l) { const t = (Array.isArray(l) ? l : []).map(String).filter(x => !/[?~]$/.test(x)).map(x => `${x} (${/^(France|TF1|TMC|TFX|Groupe TF1)/.test(x) ? 'gratuit' : 'abonnement'})`); return t.length ? ` À la télé : ${t.join(', ')}.` : '' }

  async cles() {
    if (this.k) return this.k;
    let s = await this.ctx.storage.get('vapid');
    if (!s) {
      const p = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
      s = { pub: b64(await crypto.subtle.exportKey('raw', p.publicKey)), jwk: await crypto.subtle.exportKey('jwk', p.privateKey) };
      await this.ctx.storage.put('vapid', s);
    }
    return this.k = { pub: s.pub, priv: await crypto.subtle.importKey('jwk', s.jwk, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']) };
  }

  async matchs() {
    if (this.data && Date.now() - this.lu < 5 * MIN) return this.data;
    try {
      const r = await fetch(this.app.url(this.env), { cf: { cacheTtl: 60 } }); if (!r.ok) throw Error(r.status);
      const j = await r.json(), L = {}, Q = new Set();
      for (const [c, d] of Object.entries(j.comps)) for (const [id, m] of Object.entries(d.matches || {}))
        // Sans horaire (t absent), at reste vide : la cloche est gardée et l'alerte attend que t soit connu. jour sert à refuser un match passé.
        if (m.h && m.a && m.hs == null && !m.w && Number.isFinite(Date.parse(m.t || m.d + 'T12:00:00Z'))) L[id] = { t: m.t, at: m.t ? Date.parse(m.t) : null, jour: Date.parse(m.t || m.d + 'T12:00:00Z'), h: m.h, a: m.a, v: m.v || '', c, n: d.tours?.[m.tn]?.n || d.short, tv: m.tv || d.tours?.[m.tn]?.tv || d.tv };
      for (const d of Object.values(j.comps)) { for (const t of d.tables || []) for (const x of t.rows || []) Q.add(x.t); for (const m of Object.values(d.matches || {})) { Q.add(m.h); Q.add(m.a) } }
      for (const p of Object.values(j.atp?.players || {})) Q.add(p.name);
      this.data = L; this.noms = Q; this.lu = Date.now();
    } catch (e) { console.error('données', String(e)); if (!this.data) throw e }
    return this.data;
  }

  hoteOk(ep) { try { const u = new URL(ep); return u.protocol === 'https:' && HOTES.test(u.hostname) || !!this.env.HOTE_ESSAI && u.host === this.env.HOTE_ESSAI } catch { return false } }
  liste(ep) { return this.sql.exec('SELECT m FROM cloche WHERE ep=?', ep).toArray().map(r => r.m) }
  suivies(ep) { return this.sql.exec('SELECT e FROM equipe WHERE ep=?', ep).toArray().map(r => r.e) }
  // Ce que le téléphone affiche : équipes suivies, et matchs cochés un par un ou couverts par une équipe.
  async etat(ep) {
    const M = new Set(this.liste(ep)), E = this.suivies(ep);
    if (E.length) { const non = new Set(this.sql.exec('SELECT m FROM sauf WHERE ep=?', ep).toArray().map(r => r.m)), L = await this.matchs(); for (const id in L) if (!non.has(id) && (E.includes(L[id].h) || E.includes(L[id].a))) M.add(id) }
    return { matchs: [...M], equipes: E };
  }
  inscrit(ep, s, connu) {
    if (un64(s.keys?.p256dh || '').length !== 65 || un64(s.keys?.auth || '').length !== 16) return { corps: { erreur: 'clés invalides' }, status: 400 };
    if (!connu && this.sql.exec('SELECT COUNT(*) n FROM tel').one().n >= MAX_TEL) return { corps: { erreur: 'complet' }, status: 429 };
    this.sql.exec('INSERT INTO tel(ep,p,a,vu) VALUES(?,?,?,?) ON CONFLICT(ep) DO UPDATE SET p=excluded.p,a=excluded.a,vu=excluded.vu', ep, s.keys.p256dh, s.keys.auth, Date.now());
  }
  oublie(ep) { for (const t of ['cloche', 'equipe', 'sauf', 'envoi', 'tel']) this.sql.exec(`DELETE FROM ${t} WHERE ep=?`, ep) }

  async appel(path, b, app) {
    this.app = APPS[app] || APPS.rugby;
    const R = (corps, status) => ({ corps, status });
    if (path === '/cle') return R({ cle: (await this.cles()).pub });
    const s = b?.tel, ep = s?.endpoint;
    if (!b || typeof ep !== 'string' || ep.length > 1000 || !this.hoteOk(ep)) return R({ erreur: 'téléphone inconnu' }, 400);
    const connu = this.sql.exec('SELECT essai FROM tel WHERE ep=?', ep).toArray()[0];
    if (path === '/mes-cloches') return R(connu ? await this.etat(ep) : { matchs: [], equipes: [] });
    if (path === '/cloche') {
      const id = b.match;
      if (typeof id !== 'string' || !/^[a-z0-9_-]{2,40}$/.test(id)) return R({ erreur: 'match inconnu' }, 400);
      const m = (await this.matchs())[id], E = this.suivies(ep), couvert = m && (E.includes(m.h) || E.includes(m.a));
      if (!b.on) {
        this.sql.exec('DELETE FROM cloche WHERE ep=? AND m=?', ep, id);
        if (couvert) this.sql.exec('INSERT OR IGNORE INTO sauf(ep,m) VALUES(?,?)', ep, id);
        else if (!E.length && !this.liste(ep).length) this.oublie(ep);   // plus rien de coché : on oublie le téléphone
        return R(await this.etat(ep));
      }
      if (!m) return R({ erreur: 'match inconnu' }, 404);
      if (m.jour - Date.now() < AVANT * MIN) return R({ erreur: 'trop tard' }, 409);
      if (this.liste(ep).length >= MAX_MATCHS) return R({ erreur: 'complet' }, 429);
      const non = this.inscrit(ep, s, connu); if (non) return non;
      this.sql.exec('DELETE FROM sauf WHERE ep=? AND m=?', ep, id);
      if (!couvert) this.sql.exec('INSERT OR IGNORE INTO cloche(ep,m) VALUES(?,?)', ep, id);
      return R(await this.etat(ep));
    }
    if (path === '/equipe') {
      const e = b.equipe;
      if (typeof e !== 'string' || !e || e.length > 40) return R({ erreur: 'équipe inconnue' }, 400);
      if (!b.on) {
        this.sql.exec('DELETE FROM equipe WHERE ep=? AND e=?', ep, e);
        if (!this.suivies(ep).length) { this.sql.exec('DELETE FROM sauf WHERE ep=?', ep); if (!this.liste(ep).length) this.oublie(ep) }
        return R(await this.etat(ep));
      }
      const L = await this.matchs();
      if (!this.noms.has(e)) return R({ erreur: 'équipe inconnue' }, 404);
      const non = this.inscrit(ep, s, connu); if (non) return non;
      this.sql.exec('INSERT OR IGNORE INTO equipe(ep,e) VALUES(?,?)', ep, e);
      for (const id in L) if (L[id].h === e || L[id].a === e) this.sql.exec('DELETE FROM sauf WHERE ep=? AND m=?', ep, id);   // on repart de tous ses matchs
      return R(await this.etat(ep));
    }
    if (path === '/essai') {
      if (!connu) return R({ erreur: 'activez d’abord une cloche' }, 404);
      if (Date.now() - connu.essai < 20000) return R({ erreur: 'patientez 20 secondes' }, 429);
      this.sql.exec('UPDATE tel SET essai=? WHERE ep=?', Date.now(), ep);
      const st = await this.envoie(ep, { titre: this.app.emoji + ' Les alertes fonctionnent', texte: 'Vous serez prévenu 1 h avant chaque match coché.', tag: 'essai', onglet: '' });
      return R({ ok: st >= 200 && st < 300, code: st });
    }
    return R({ erreur: 'adresse inconnue' }, 404);
  }

  // Chaque minute : les matchs cochés qui commencent dans une heure ou moins, pas encore annoncés à cet horaire.
  async tic(app) {
    this.app = APPS[app] || APPS.rugby;
    if (!this.sql.exec('SELECT 1 FROM tel LIMIT 1').toArray().length) return 0;
    const L = await this.matchs(), now = Date.now(); let n = 0;
    for (const id in L) {
      const m = L[id]; if (!m.at) continue;
      const reste = (m.at - now) / MIN; if (reste > AVANT + .5 || reste < TROP_TARD) continue;
      const min = Math.round(reste), h = new Intl.DateTimeFormat('fr-FR', { timeZone: 'Europe/Paris', hour: '2-digit', minute: '2-digit' }).format(m.at);
      const msg = { titre: `${this.app.emoji} ${m.h} – ${m.a}`, texte: `${this.app.debut} à ${h}, dans ${min >= 58 ? '1 heure' : min + ' minutes'}. ${[m.n, m.v].filter(Boolean).join(', ')}.${this.tele(m.tv)}`, tag: id, onglet: m.c };
      // 40 envois par minute au plus (limite de l'offre gratuite) ; le reste part à la minute suivante.
      for (const r of this.sql.exec(`SELECT ep FROM (SELECT ep FROM cloche WHERE m=? UNION SELECT ep FROM equipe WHERE e IN (?,?) AND ep NOT IN (SELECT ep FROM sauf WHERE m=?))
        WHERE ep NOT IN (SELECT ep FROM envoi WHERE m=? AND t=?) LIMIT ?`, id, m.h, m.a, id, id, m.t, 40 - n).toArray()) {
        const st = await this.envoie(r.ep, msg); n++;
        if (st >= 200 && st < 300) this.sql.exec('INSERT OR REPLACE INTO envoi(ep,m,t) VALUES(?,?,?)', r.ep, id, m.t);
      }
      if (n >= 40) break;
    }
    return n;
  }

  async envoie(ep, msg) {
    const t = this.sql.exec('SELECT p,a FROM tel WHERE ep=?', ep).toArray()[0]; if (!t) return 0;
    try {
      const k = await this.cles(), aud = new URL(ep).origin, now = Math.floor(Date.now() / 1000);
      let j = this.jwt[aud];
      if (!j || j.exp < now + 3600) {
        const exp = now + 12 * 3600, x = b64(enc.encode('{"typ":"JWT","alg":"ES256"}')) + '.' + b64(enc.encode(JSON.stringify({ aud, exp, sub: this.env.SITE + this.app.page })));
        j = this.jwt[aud] = { exp, v: x + '.' + b64(await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k.priv, enc.encode(x))) };
      }
      const r = await fetch(ep, { method: 'POST', body: await chiffre(JSON.stringify(msg), un64(t.p), un64(t.a)), headers: { authorization: `vapid t=${j.v}, k=${k.pub}`, 'content-encoding': 'aes128gcm', 'content-type': 'application/octet-stream', ttl: '1800', urgency: 'high' } });
      if (r.status === 404 || r.status === 410) this.oublie(ep);
      else if (!r.ok) console.error('envoi', r.status, (await r.text()).slice(0, 200));
      return r.status;
    } catch (e) { console.error('envoi', String(e)); return 0 }
  }
}

// Chiffrement Web Push (RFC 8291, aes128gcm) : seul le téléphone peut lire le message.
async function chiffre(texte, pub, auth) {
  const H = async (salt, ikm, info, n) => new Uint8Array(await crypto.subtle.deriveBits({ name: 'HKDF', hash: 'SHA-256', salt, info }, await crypto.subtle.importKey('raw', ikm, 'HKDF', false, ['deriveBits']), n * 8));
  const e = await crypto.subtle.generateKey({ name: 'ECDH', namedCurve: 'P-256' }, true, ['deriveBits']), ep = new Uint8Array(await crypto.subtle.exportKey('raw', e.publicKey));
  const sec = new Uint8Array(await crypto.subtle.deriveBits({ name: 'ECDH', public: await crypto.subtle.importKey('raw', pub, { name: 'ECDH', namedCurve: 'P-256' }, false, []) }, e.privateKey, 256));
  const ikm = await H(auth, sec, cat(enc.encode('WebPush: info\0'), pub, ep), 32), salt = crypto.getRandomValues(new Uint8Array(16));
  const cek = await H(salt, ikm, enc.encode('Content-Encoding: aes128gcm\0'), 16), iv = await H(salt, ikm, enc.encode('Content-Encoding: nonce\0'), 12);
  const c = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await crypto.subtle.importKey('raw', cek, 'AES-GCM', false, ['encrypt']), cat(enc.encode(texte), new Uint8Array([2]))));
  return cat(salt, new Uint8Array([0, 0, 16, 0, 65]), ep, c);
}
