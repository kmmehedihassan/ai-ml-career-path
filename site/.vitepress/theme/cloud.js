// Everything that talks to Firebase. It is large, so account.js loads it only for people who sign in.
import { initializeApp } from 'firebase/app'
import {
  EmailAuthProvider, GoogleAuthProvider, browserLocalPersistence, browserPopupRedirectResolver, connectAuthEmulator, createUserWithEmailAndPassword, deleteUser,
  indexedDBLocalPersistence, initializeAuth, reauthenticateWithCredential, reauthenticateWithPopup, sendPasswordResetEmail, signInWithEmailAndPassword, signInWithPopup, signOut,
} from 'firebase/auth'
import { connectFirestoreEmulator, deleteDoc, doc, getFirestore, runTransaction, serverTimestamp } from 'firebase/firestore/lite'
import config, { testing } from './account-config.js'

const app = initializeApp(config)
const auth = initializeAuth(app, { persistence: [indexedDBLocalPersistence, browserLocalPersistence] })
const db = getFirestore(app)
if (testing) {
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true })
  connectFirestoreEmulator(db, '127.0.0.1', 8080)
}
const place = () => doc(db, 'progress', auth.currentUser.uid)
const LARGEST = 900_000       // letters. One document may hold a little more than this.

export const current = async () => { await auth.authStateReady(); return auth.currentUser }
export const withGoogle = async () => (await signInWithPopup(auth, new GoogleAuthProvider(), browserPopupRedirectResolver)).user
export const signIn = async (email, password) => (await signInWithEmailAndPassword(auth, email, password)).user
export const signUp = async (email, password) => (await createUserWithEmailAndPassword(auth, email, password)).user
export const sendReset = (email) => sendPasswordResetEmail(auth, email)
export const leave = () => signOut(auth)
export const usesPassword = () => auth.currentUser?.providerData.some((p) => p.providerId === 'password') || false

// Read what the account has, let `decide` join it with this device, and save the result.
// If another device saves in the same second, Firebase starts again with the new data.
export const exchange = (decide) => runTransaction(db, async (t) => {
  const found = await t.get(place())
  const { next, changed } = decide(found.exists() ? JSON.parse(found.data().data) : null)
  if (changed) {
    const data = JSON.stringify(next)
    if (data.length > LARGEST) throw Object.assign(new Error('too large'), { code: 'too-large' })
    t.set(place(), { data, saved: serverTimestamp() })
  }
  return next
})

// Firebase deletes an account only shortly after a sign-in, so ask again first.
export async function removeEverything(password) {
  const user = auth.currentUser
  if (usesPassword()) await reauthenticateWithCredential(user, EmailAuthProvider.credential(user.email, password))
  else await reauthenticateWithPopup(user, new GoogleAuthProvider(), browserPopupRedirectResolver)
  await deleteDoc(place())
  await deleteUser(user)
}
