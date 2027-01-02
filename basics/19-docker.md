# Docker: pack the kitchen

> **In one line:** pack your program together with everything it needs, so it runs the same everywhere.

**Level:** medium. **Time:** 90 minutes. **You need:** [a solid API](18-a-solid-api.md), and [Docker Desktop](https://docs.docker.com/get-started/get-docker/) on a computer.

![A recipe called Dockerfile becomes an image, a frozen meal. The image becomes containers, the meals being served. One image, many containers](../figures/docker-words.svg)

## Why?

"It works on my computer." Your friend has a different Python, other library versions, and a file you forgot to mention. Docker sends the **whole kitchen**, not only the recipe.

Three words:

- **Dockerfile:** the recipe, a text file you write
- **Image:** the finished package, frozen
- **Container:** the package, running

## 1. The recipe

Your folder:

```text
my-api/
  Dockerfile
  .dockerignore
  requirements.txt
  main.py
```

The `Dockerfile`:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home app
USER app

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Read it aloud:

1. **FROM:** start with a small Linux that has Python 3.12.
2. **WORKDIR:** work in the folder /app.
3. **COPY, RUN:** bring the shopping list, and install it.
4. **COPY . .:** now bring the code.
5. **USER:** don't run as the boss. If someone breaks in, they get less.
6. **CMD:** what to do when the container starts.

## 2. Why is the code copied last?

Docker builds in **layers**, and remembers each one. If a layer didn't change, it is taken from memory.

![Four layers in a stack. The code layer at the top changes often, so only that one is built again](../figures/docker-layers.svg)

You change your code fifty times a day, and the libraries once a month. With the code **last**, a new build takes seconds. With `COPY . .` first, every small change installs everything again.

## 3. What stays home

`.dockerignore` works like `.gitignore`:

```text
.git
.env
.venv
__pycache__
data/
```

**Never put a password or key in an image.** Anyone who has the image can take it out, even if a later line deletes it. Give secrets when you start the container.

## 4. Build and run

```bash
docker build -t my-api .                       # cook: make the image
docker run --rm -p 8000:8000 my-api            # serve: start a container
```

Open `http://localhost:8000/docs`. `-p 8000:8000` opens a door: *port 8000 on my computer* leads to *port 8000 in the container*.

With a secret from your `.env` file:

```bash
docker run --rm -p 8000:8000 --env-file .env my-api
```

## 5. Look inside

```bash
docker ps                     # what is running?
docker logs <name>            # what did it say?
docker exec -it <name> sh     # walk inside and look around
docker stop <name>
```

## When it doesn't work

| You see | Usually |
| --- | --- |
| The page doesn't open, but the log looks fine | You forgot `--host 0.0.0.0`, so it only listens inside the container. Or you forgot `-p` |
| `port is already allocated` | Something uses 8000. Try `-p 8001:8000` |
| `ModuleNotFoundError` | The library is missing in `requirements.txt` |
| The build is very slow each time | The code is copied before the `pip install` |
| The image is gigabytes big | Use the `-slim` Python, and check `.dockerignore` |

**Pin your versions.** `fastapi==0.115.0` builds the same thing next year. `fastapi` alone builds a surprise. Get your own list with `pip freeze`.

## Do it now

1. Build the image of the [model API example](../examples/model_api/README.md). It already works.
2. Change **one line** towards your own API, and build again.
3. Repeat until it is yours. If it breaks, you know which line did it.
4. Ask a friend to run it with only your README.

## Check yourself

1. What is the difference between an image and a container?
2. Why do you copy `requirements.txt` before the code?
3. The server runs, but the browser can't reach it. Name two things to check.

<details>
<summary>Answers</summary>

1. The image is the frozen package. A container is that package running, and one image can have many.
2. Docker keeps the installed libraries from last time, as long as that file didn't change.
3. `--host 0.0.0.0` in the command, and `-p 8000:8000` when you start it.

</details>

**Next:** [Checks that run themselves](20-automatic-checks.md)
