// The address of the login service. Setup: login/README.md
// These values are public by design. They say where the door is, and the rules in login/firestore.rules are the lock.
// While this is null, the site hides everything about accounts.
const config = {
  apiKey: 'AIzaSyDXIGvDpt5WYCrxynsqziNj_eN30KngAQk',
  authDomain: 'ai-ml-career-path.firebaseapp.com',
  projectId: 'ai-ml-career-path',
  appId: '1:1030876556895:web:3273093c9d98930a1d75ea',
}
// Made a copy of this repo? Put your own project above and your GitHub name here.
// Until then your site has no accounts, and nobody's progress lands in a stranger's database.
const owner = 'kmmehedihassan'

// A pretend project on your own computer, for the tests.
const test = { apiKey: 'demo', projectId: 'demo-career-path', authDomain: 'demo-career-path.firebaseapp.com' }

export const testing = Boolean(import.meta.env?.VITE_ACCOUNT_TEST)
export default testing ? test : __OWNER__ === owner ? config : null
