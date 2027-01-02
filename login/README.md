# The login system

Visitors can sign in with Google or an email, and their progress follows them to every device. It runs on [Firebase](https://firebase.google.com), on the free plan, without a credit card.

**This site is already set up.** The steps below are for your own copy. Until you finish them, a copy of this site hides everything about accounts.

## Set it up, once (about 10 minutes)

**1. Make a project**

1. Open [console.firebase.google.com](https://console.firebase.google.com) and sign in with your Google account.
2. Press **Create a project**. Name it `ai-ml-career-path`. People see this name when they sign in with Google.
3. Switch Google Analytics **off**. The site doesn't need it, and the privacy page says that nothing is sold or tracked.

**2. Switch on the two ways to sign in**

1. In the menu, open **Authentication** and press **Get started**.
2. Under **Sign-in method**, enable **Email/Password**. Leave "Email link" off.
3. Press **Add new provider**, choose **Google**, enable it, choose your email as support email, and save.
4. Under **Settings**, **Authorized domains**, add your site's address, such as `kmmehedihassan.github.io`.

**3. Make the database**

1. In the menu, open **Firestore Database** and press **Create database**. Choose **Standard edition** if it asks.
2. Location: `asia-south1` (Mumbai) is close to Bangladesh. You can't change it later.
3. Choose **production mode**. It starts locked.
4. Open the **Rules** tab, delete what is there, paste the whole file [`firestore.rules`](firestore.rules), and press **Publish**.

**Don't skip the last step, and never choose "test mode".** The rules are the lock on everybody's progress.

**4. Connect the website**

1. Press the gear next to "Project overview", and then **Project settings**.
2. Under **Your apps**, press the `</>` button. Name it `website`. You don't need Firebase Hosting.
3. It shows a `firebaseConfig`. Copy the part in curly brackets into [`site/.vitepress/theme/account-config.js`](../site/.vitepress/theme/account-config.js), in place of the one that is there, and change `owner` to your GitHub name:

```js
const config = {
  apiKey: '...',
  authDomain: '...',
  projectId: '...',
  appId: '...',
}
```

4. Commit and push. A few minutes later **Sign in** is at the top of every page.

**Is it safe to publish these values?** Yes. Every visitor's browser needs them, so they can't be secret. They say where the door is, and the rules are the lock. GitHub may warn you about a "Google API key". For this key you can close the warning. A **service account key** is different: it opens everything, so never put one here.

**5. Try it**

1. Sign in on your phone and tick a step.
2. Open the site on your laptop, sign in, and look for the tick.
3. In Firebase, under **Firestore Database**, you see one document for each person.

## What the free plan allows

| | Free |
| --- | --- |
| People who sign in | 3,000 a day |
| Saves | 20,000 a day |
| Reads | 50,000 a day |
| Storage | 1 GiB |
| Emails to reset a password | 150 a day |

From [pricing](https://firebase.google.com/pricing) and [limits](https://firebase.google.com/docs/auth/limits), in January 2027. If a limit is reached, nobody has to pay and nobody loses anything. Progress stays in the browser, and is saved later.

## How it works

| File | What it does |
| --- | --- |
| [`firestore.rules`](firestore.rules) | One document for each person. Only the owner can open it |
| [`test_rules.mjs`](test_rules.mjs) | Tries 15 ways to get in, as an attacker would |
| [`merge.js`](../site/.vitepress/theme/merge.js) | Joins the progress of two devices, without losing anything |
| [`account.js`](../site/.vitepress/theme/account.js) | Decides when to save. At most twice a minute, and when somebody leaves the page |
| [`cloud.js`](../site/.vitepress/theme/cloud.js) | The only file that talks to Firebase. It loads only for people who sign in |

Everything is saved **in the browser first**, and then in the account. So the site is as fast as before, and it works without internet.

## Test it on your own computer

You need Node and Java. Nothing here touches the real project.

```bash
node site/check_account.mjs       # joining two devices
cd login
npx firebase-tools@14 emulators:exec --project demo-career-path "node test_rules.mjs"
```

To click through it yourself, leave `npx firebase-tools@14 emulators:start --project demo-career-path` running, and in another terminal:

```bash
cd site
VITE_ACCOUNT_TEST=1 npm run build
npm run preview
```

## When somebody asks you to delete their account

Send them to the [account page](https://kmmehedihassan.github.io/ai-ml-career-path/account), where they can do it alone. If they can't sign in, delete the person under **Authentication**, and the document with the same code under **Firestore Database**. First make sure that they really own that email address.
