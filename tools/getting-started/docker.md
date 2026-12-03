# Getting started with Docker

**State: working draft.** Part of [Getting started](README.md).

Docker runs our projects in "containers": small, sealed boxes that hold an app and everything it needs. The point is simple: if it runs in Docker on one computer, it runs the same way on yours and on our servers. No "works on my machine."

## 1. Install Docker Desktop

1. Download from https://www.docker.com/products/docker-desktop/
2. Windows: the installer will ask to use **WSL 2**. Say yes. It may ask you to restart.
3. Mac: pick Apple chip or Intel chip to match your computer.
4. Open Docker Desktop and wait until it says it's running (a green status at the bottom-left).

Check it worked. Open a terminal (or the terminal in VS Code) and run:

```
docker --version
docker run hello-world
```

If you see "Hello from Docker!", you're set.

## 2. A few words you'll hear

- **Image**: the recipe/package for an app.
- **Container**: a running copy of an image.
- **Compose**: a file (`compose.yaml`) that says which containers a project needs and how they connect. Most of our projects have one.
- **Port**: the number in an address like `http://localhost:8100`. It's how you reach the app running in the container from your browser.

## 3. Run one of our projects

Once you've cloned a repo (see the [GitHub guide](github.md)):

```
cd <repo-name>
docker compose up --build
```

The first run downloads things and can take a few minutes. When it settles, open the address the project's README gives you (for example `http://localhost:8100`) in your browser.

To stop it: press `Ctrl+C` in the terminal, then:

```
docker compose down
```

## 4. When something goes wrong

- **"Cannot connect to the Docker daemon"**: Docker Desktop isn't running. Open it and try again.
- **"Port is already allocated"**: something else is using that port. Stop the other container (`docker ps` lists them, `docker stop <id>` stops one) or restart Docker Desktop.
- **Anything else**: copy the last 20 or so lines of the error into `#tools` on Discord. Errors look scary but they're usually one line of real information hiding in a lot of noise, and we'll find it together.

## Open questions

- [ ] Did a step not match what you saw on screen? Note it here.
