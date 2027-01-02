// Test the lock on people's progress. See login/README.md for how to run it.
// It talks to the test server directly, like an attacker would, and not through the website.
import assert from 'node:assert/strict'

const AUTH = 'http://127.0.0.1:9099/identitytoolkit.googleapis.com/v1/accounts:signUp?key=demo'
const DB = 'http://127.0.0.1:8080/v1/projects/demo-career-path/databases/(default)/documents'

async function person(email) {
  const r = await fetch(AUTH, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, password: 'mango-tree-9', returnSecureToken: true }) })
  const { localId, idToken } = await r.json()
  return { uid: localId, token: idToken }
}
async function ask(path, { as, method = 'GET', body } = {}) {
  const headers = { 'Content-Type': 'application/json', ...(as && { Authorization: `Bearer ${as.token}` }) }
  return (await fetch(DB + path, { method, headers, body: body && JSON.stringify(body) })).status
}
const save = (uid, as, fields, time = true) => ask(':commit', {
  as, method: 'POST', body: { writes: [{
    update: { name: `projects/demo-career-path/databases/(default)/documents/progress/${uid}`, fields },
    ...(time && { updateTransforms: [{ fieldPath: 'saved', setToServerValue: 'REQUEST_TIME' }] }),
  }] },
})
const text = (s) => ({ data: { stringValue: s } })

const stamp = Date.now()
const mina = await person(`mina${stamp}@example.com`), rafi = await person(`rafi${stamp}@example.com`)
const OK = 200, NO = 403

assert.equal(await save(mina.uid, mina, text('{}')), OK, 'Mina saves her own progress')
assert.equal(await ask(`/progress/${mina.uid}`, { as: mina }), OK, 'Mina reads it')
assert.equal(await ask(`/progress/${mina.uid}`, { as: rafi }), NO, 'Rafi reads it')
assert.equal(await ask(`/progress/${mina.uid}`), NO, 'a stranger reads it')
assert.equal(await save(mina.uid, rafi, text('{}')), NO, 'Rafi changes it')
assert.equal(await save(mina.uid, null, text('{}')), NO, 'a stranger changes it')
assert.equal(await ask(`/progress/${mina.uid}`, { as: rafi, method: 'DELETE' }), NO, 'Rafi deletes it')
assert.equal(await ask('/progress', { as: mina }), NO, 'somebody lists everybody')
assert.equal(await ask(':runQuery', { as: mina, method: 'POST', body: { structuredQuery: { from: [{ collectionId: 'progress' }] } } }), NO, 'somebody searches everybody')
assert.equal(await ask('/other/thing', { as: mina }), NO, 'another collection')
assert.equal(await save(mina.uid, mina, text('x'.repeat(900_001))), NO, 'far too much data')
assert.equal(await save(mina.uid, mina, { ...text('{}'), admin: { booleanValue: true } }), NO, 'an extra field')
assert.equal(await save(mina.uid, mina, { data: { integerValue: '5' } }), NO, 'not a text')
assert.equal(await save(mina.uid, mina, text('{}'), false), NO, 'without the time of the server')
assert.equal(await ask(`/progress/${mina.uid}`, { as: mina, method: 'DELETE' }), OK, 'Mina deletes her own')
console.log('OK: 15 tries. Everybody can reach their own progress, and nobody else\'s')
