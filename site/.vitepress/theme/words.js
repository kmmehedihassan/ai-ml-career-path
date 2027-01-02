// The few words around a lesson, in the language of the page.
import { computed } from 'vue'
import { useRoute } from 'vitepress'

const digits = (x) => String(x).replace(/\d/g, (d) => '০১২৩৪৫৬৭৮৯'[d])
const EN = {
  part: (n, of) => `Part ${n} of ${of}`, goOn: 'Go on:', whole: 'Show the whole page', parts: 'One part at a time', stopped: (n) => `You stopped at part ${n}.`, goThere: 'Go there',
  guess: 'What does it print?', think: 'Say your guess first.', look: 'Show me',
  question: (n, of) => `Question ${n} of ${of}`, say: 'Say your answer out loud. Then look.', answer: 'Show the answer', knew: 'I knew it', missed: 'Not yet',
  score: (n, of) => `You knew ${n} of ${of}.`, all: 'They come back in a few days, just before you would forget them.',
  some: 'What you missed comes back tomorrow, on the Today page.', again: 'Ask me again',
  shouldPrint: 'It should print:', check: 'Check my code', stop: 'Stop', restart: 'Start this task again', solved: 'Solved',
  yes: 'Yes, that’s it!', compare: 'Compare with the answer below. Yours may be different, and just as good.', notYet: 'Not yet.', yours: 'Yours prints:',
  week: (n) => `Week ${n}`, step: (n, of) => `, step ${n} of ${of}.`, seeWeek: (n) => `See week ${n}`, did: 'You have done this step.', done: 'Done. ', next: 'Next:', last: 'That was the last step!', toWeek: 'Back to the week',
  getting: 'Getting Python ready. The first time takes a moment.', running: 'Running...',
}
const BN = {
  part: (n, of) => `অংশ ${digits(n)} / ${digits(of)}`, goOn: 'এরপর:', whole: 'পুরো পেজ দেখান', parts: 'এক অংশ করে দেখান', stopped: (n) => `আপনি অংশ ${digits(n)}-এ থেমেছিলেন।`, goThere: 'সেখানে যান',
  guess: 'এটি কী ছাপবে?', think: 'আগে মনে মনে একটা উত্তর ভাবুন।', look: 'দেখান',
  question: (n, of) => `প্রশ্ন ${digits(n)} / ${digits(of)}`, say: 'আগে মুখে উত্তর বলুন। তারপর দেখুন।', answer: 'উত্তর দেখান', knew: 'জানতাম', missed: 'এখনো না',
  score: (n, of) => `${digits(of)}টির মধ্যে ${digits(n)}টি জানতেন।`, all: 'কয়েক দিন পর, ভুলে যাওয়ার ঠিক আগে, প্রশ্নগুলো আবার আসবে।',
  some: 'যেগুলো পারেননি, সেগুলো কাল Today পেজে আবার আসবে।', again: 'আবার জিজ্ঞেস করুন',
  shouldPrint: 'যা ছাপার কথা:', check: 'আমার কোড দেখুন', stop: 'থামান', restart: 'শুরু থেকে করুন', solved: 'হয়ে গেছে',
  yes: 'হ্যাঁ, ঠিক হয়েছে!', compare: 'নিচের উত্তরের সঙ্গে মিলিয়ে দেখুন। আপনারটা আলাদা হতে পারে, তাতে সমস্যা নেই।', notYet: 'এখনো হয়নি।', yours: 'আপনার কোড ছাপছে:',
  week: (n) => `সপ্তাহ ${digits(n)}`, step: (n, of) => `, ধাপ ${digits(n)} / ${digits(of)}।`, seeWeek: (n) => `সপ্তাহ ${digits(n)} দেখুন`, did: 'এই ধাপটি হয়ে গেছে।', done: 'শেষ! ', next: 'এরপর:', last: 'এটাই শেষ ধাপ ছিল!', toWeek: 'সপ্তাহের পেজে ফিরুন',
  getting: 'Python তৈরি হচ্ছে। প্রথমবার একটু সময় লাগে।', running: 'চলছে...',
}
export function useWords() {
  const route = useRoute()
  return computed(() => (route.path.includes('/bn/') ? BN : EN))
}
