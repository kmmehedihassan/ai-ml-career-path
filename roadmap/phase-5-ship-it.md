# Phase 5: Ship it, step by step

**Weeks 27 to 30.** At the end a stranger can use what you built, and you know when it breaks.

## Week 27: A model behind an API

**The idea:** in week 8 you built the counter. Now a model works in the kitchen.

- [ ] **Learn, 1 h:** [From notebook to product](../lessons/12-shipping.md)
  - **How:** Look at the map at the top. Which boxes does your project have already?
  - **Done when:** you know which box is missing
- [ ] **Learn, 2 h:** [A solid API](../basics/18-a-solid-api.md)
  - **How:** Press **Try it**, then send each example something wrong
  - **Done when:** you know whose fault a 422 is, and whose a 500 is
- [ ] **Practise, 2 h:** Run the [model API example](../examples/model_api/README.md), and break it with bad input
  - **How:** Send text for a number, a missing field, and a number a million times too big
  - **Done when:** you found one thing it should refuse better
- [ ] **Build, 5 h:** Put project 2 or 3 behind your own API
  - **How:** Load the model once at the start. Put the model version in every answer
  - **Done when:** bad input gets a clear error, and never a 500

**Move on when:** bad input returns a clear error, and each answer names the model version.

**Want the full manual?** The [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) is very good. Use it to look things up.

## Week 28: The same everywhere

**The idea:** pack the code together with everything it needs.

- [ ] **Learn, 2 h:** [Docker: pack the kitchen](../basics/19-docker.md)
  - **How:** Install Docker first, because the download takes a while. Then type the commands along with the lesson
  - **Done when:** you can say the difference between an image and a container
- [ ] **Practise, 2 h:** Build and run the example from the [model API](../examples/model_api/README.md)
  - **How:** It already works, so any problem is about Docker, and not about your code
  - **Done when:** `/docs` opens in your browser
- [ ] **Build, 4 h:** A Dockerfile for your own API
  - **How:** Change the example's file **one line at a time**, and build after each change
  - **Done when:** it runs with one command
- [ ] **Explain, 2 h:** Ask a friend to run it with only your README
  - **How:** Sit beside them and say nothing. Write down where they stop. Then repair the README
  - **Done when:** it runs on their computer

**Move on when:** it runs on another computer.

**Nothing works?** This is the fourth dip. Build the example's Dockerfile first, then change one line at a time towards yours.

## Week 29: A robot that checks

**The idea:** tests only help if they run every time.

- [ ] **Learn, 1 h:** [Checks that run themselves](../basics/20-automatic-checks.md)
  - **How:** Copy the small YAML file into one of your projects while you read
  - **Done when:** the **Actions** tab shows a green check
- [ ] **Build, 3 h:** Write five tests for your API
  - **How:** At least two with bad input. One checks that the same input gives the same answer
  - **Done when:** they pass on your computer and on GitHub
- [ ] **Practise, 1 h:** Break the code on purpose, on a branch
  - **How:** Push it, open a pull request, and read the red log
  - **Done when:** you found the failing line in the log
- [ ] **Learn, 1 h:** [Building with AI coding tools](../lessons/20-ai-coding-tools.md)
  - **How:** You have tests now, so a helper can be checked. Let one review your five tests
  - **Done when:** you found one thing that it got wrong or missed
- [ ] **Practise, 3 h:** [Exercise 19](../exercises/README.md)
  - **How:** Write down on paper how long it should wait: 1, 2, 4 seconds
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** What can you test about a model that has no single right answer?
  - **How:** Think of shapes, ranges, and a lowest score
  - **Done when:** you have four ideas

**Move on when:** a broken change is caught before release.

## Week 30: Know when it breaks

**The idea:** ML fails quietly, so you have to go and look.

- [ ] **Learn, 1 h:** [Put it online, and watch it](../basics/21-going-live.md)
  - **How:** Read it once, and tick the list at the end for your own project
  - **Done when:** you know what you still have to do
- [ ] **Practise, 4 h:** Exercises [17 and 18](../exercises/README.md)
  - **How:** In 17 the data changes. In 18 you decide whether a difference is real
  - **Done when:** every test is green
- [ ] **Build, 4 h:** Put your service online, and log time, errors and cost
  - **How:** Follow the lesson. Send the link to three people
  - **Done when:** somebody else used it, and you can see it in your log
- [ ] **Practise, 1 h:** Turn something off, and wait
  - **How:** Look at the clock. How long until you notice?
  - **Done when:** the alarm reaches you within an hour, and the checklist in [project 5](projects.md#project-5-ship-and-monitor-a-service) is done

**Move on when:** you would know within an hour if it broke.

**You can now:** do something many ML candidates can't: put a model in front of users.

**Next:** [Phase 6: get hired](phase-6-get-hired.md)
