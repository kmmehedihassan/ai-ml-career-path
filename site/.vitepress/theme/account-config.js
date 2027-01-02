// The address of the login service. Setup: login/README.md
// These values are public by design. They say where the door is, and the rules in login/firestore.rules are the lock.
// While this is null, the site hides everything about accounts.
const config = null

// A pretend project on your own computer, for the tests.
const test = { apiKey: 'demo', projectId: 'demo-career-path', authDomain: 'demo-career-path.firebaseapp.com' }

export const testing = Boolean(import.meta.env?.VITE_ACCOUNT_TEST)
export default testing ? test : config
