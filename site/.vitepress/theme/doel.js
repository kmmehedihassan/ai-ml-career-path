// Things Doel says when you poke him. Short, kind, and only mildly funny.
export const lines = [
  'Poke! That is my belly.',
  'I studied for five minutes. I am basically a professor.',
  'Why did the model fail the exam? It memorised last year’s paper.',
  'My favourite loop is the one around the tree.',
  'I tried to overfit my nest. Now only I fit in it.',
  'Ten minutes now beats two hours “tomorrow”.',
  'Bugs? Delicious. Oh, you mean in the code.',
  'A tree joined the random forest. It wanted more votes.',
  'You don’t have to feel ready. I jumped out of a nest once.',
  'I asked an LLM for directions. It was very confident. I am now in Peru.',
  'Gradient descent is just walking downhill with maths.',
  'If it works the first time, be suspicious.',
  'Rest is part of the plan. Even I sleep.',
  'NULL walked into a bar. Nobody was there.',
  'Somewhere, a senior engineer is also searching how to exit Vim.',
  'Small steps. I have tiny legs, and I still get there.',
  'Read the last line of the error. It is trying to help.',
  'I keep my code clean. My nest, not so much.',
]

export function pick(list, not) {
  const rest = list.filter((x) => x !== not)
  return rest[Math.floor(Math.random() * rest.length)]
}
