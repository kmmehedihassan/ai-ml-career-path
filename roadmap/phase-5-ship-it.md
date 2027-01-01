# Phase 5: Ship it, step by step

**Weeks 27 to 30.** At the end a stranger can use what you built, and you know when it breaks.

## Week 27: A model behind an API

**The idea:** in week 8 you built the counter. Now a model works in the kitchen.

- [ ] **1 h:** Read [lesson 12](../lessons/12-shipping.md)
- [ ] **2 h:** Run the [model API example](../examples/model_api/README.md) and break it with bad input
- [ ] **2 h:** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/): response models, handling errors and dependencies
- [ ] **5 h:** Put project 2 or 3 behind your own API

**Move on when:** bad input returns a clear error, and each answer names the model version.

## Week 28: The same everywhere

**The idea:** pack the code together with everything it needs.

- [ ] **4 h:** [Docker: get started](https://docs.docker.com/get-started/)
- [ ] **4 h:** Write a Dockerfile for your API and run it
- [ ] **1 h:** Ask a friend to run it on their computer, using only your README
- [ ] **1 h:** Fix the README where they got stuck

**Move on when:** it runs on another computer.

**Nothing works?** This is the fourth dip. Build the example's Dockerfile first, then change one line at a time towards yours.

## Week 29: A robot that checks

**The idea:** tests only help if they run every time.

- [ ] **3 h:** Write five tests for your API, including two for bad input
- [ ] **2 h:** Run them on GitHub after each push. Copy the idea from [this repo](../.github/workflows/check.yml)
- [ ] **4 h:** Do [exercise 19](../exercises/README.md)
- [ ] **1 h:** Break the code on purpose, push to a branch and watch it get caught

**Move on when:** a broken change is caught before release.

## Week 30: Know when it breaks

**The idea:** ML fails quietly, so you have to go and look.

- [ ] **4 h:** Do [exercises 17 and 18](../exercises/README.md)
- [ ] **4 h:** Deploy your service, and log time, errors and cost
- [ ] **1 h:** Turn something off. How long until you notice?
- [ ] **1 h:** Finish the checklist in [project 5](projects.md#project-5-ship-and-monitor-a-service)

**Move on when:** you would know within an hour if it broke.

**You can now:** do something many ML candidates can't: put a model in front of users.

**Next:** [Phase 6: get hired](phase-6-get-hired.md)
