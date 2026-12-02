# Ringfour documentation style

Use this guide for public Ringfour docs and the docstrings that feed them. The repository's `agents/documentation.md` identifies its pages, technical sources, and checks.

## Choose a voice that fits the page

| Page | Voice | Structure |
| --- | --- | --- |
| API, CLI command, profile field | Technical English inspired by ASD-STE100 | Purpose, input and defaults, result and side effects, errors, example |
| Install, configure, troubleshoot | Direct technical English | Outcome, prerequisites, ordered steps, visible result, recovery when relevant |
| Hello, SDK tutorial, robot or product concept | Conversational, curious, technically grounded | Start with a concrete situation, show the mechanism, give the reader something to run or observe, suggest one meaningful variation |
| Studio walkthrough | Brief and practical | One task, exact UI labels, screenshots at decisions or results |

### Technical English

Use short sentences and active verbs. Use the same term each time for the same object. In a procedure, start with the action and use one main action per step. Keep conditions next to the instructions they change. Use exact identifiers, types, units, defaults, and UI labels. For Python reference, give the signature and the behavior a caller can rely on, including blocking, timeout, cancellation, and state changes where applicable. For CLI commands, explain what changes, what comes back, and what the reader does next. For profile fields, state what the Agent reads and which conditions make the capability available.

Use industry and Ringfour vocabulary where it makes the contract precise. Treat ASD-STE100 as a source of writing rules. Describe material as compliant only when formal compliance has been verified.

> Start the installed App in Studio. Ringfour creates a run. Open the run to check its status.

### Tutorial and concept voice

Open with a problem you can picture. Explain the detail that makes the solution click, then let code, output, or a screenshot carry the explanation. A short aside is welcome when it helps someone understand why an approach is interesting. Use contractions where they sound natural. Use “you” and concrete verbs. Skip the marketing adjectives, invented anecdotes, and filler.

> You can already send the robot to a point on the map. What happens if you let the map pick the next point? Find the free cells at the edge of what the robot knows, pick a viewpoint nearby, and send it to Nav2. Once the robot arrives, read the map again. Change how you score those viewpoints and see where it goes.

Use Peridio's Learn pages as a model for a first run with a visible result. Use NumPy's topic index and docstring conventions for browsing and exact lookup. Use SciPy's worked examples as a model for showing how a small operation becomes useful in a larger task. For the editorial voice, use Cristian Dragomir's writing as a reference for starting with a concrete incident or observation and turning it into an explanation of how something works.

## Page formats

- **Tutorial.** Open with the result. List only the prerequisites the reader must act on. Show the complete code or link to a runnable source file. Give each step an observable result where useful. End with one change the reader can try and link to the API it uses.
- **SDK example.** State the job and required capabilities. Name the robot or simulator and versions you verified. Show imports and setup, use comments to explain the decisions in the code, and say what the reader will see. Frontier exploration is the model. Start from the occupancy grid as a NumPy array, show how SciPy finds a boundary, and leave the reader an exploration policy they can change.
- **Reference.** Lead with what the item does. Use the actual signature or schema and state defaults, units, returns, side effects, and relevant failures. Organize entries by topic and link to related types and examples. Derive machine-readable details from the shipped artifact wherever the repo has a generator.
- **Concept.** Explain one idea or relationship with a concrete example. Link to the procedure and reference that carry the exact instructions.
- **Studio.** Title each page after the task. Use current button and field labels. Show screenshots where they help the reader find the control, understand the decision, or recognize the result. Give images descriptive alt text.

## Keep the docs consistent

- Use `App`, `Agent`, `Daemon`, `Studio`, `Timeline`, and `Logbook` as product terms. Use lowercase for release, installation, run, workspace, profile, and capability in prose. Preserve exact CLI, Python, YAML, and UI spelling.
- Write example commands as code with a language identifier. Say where to run them and define placeholders before use. Include expected output only when it was verified or clearly label it as illustrative.
- Preserve established public URLs and anchors when possible. Coordinate redirects and cross-repo links when moving pages. Prefer one canonical explanation, with links from related tasks.
- Read the implementation and tests when behavior matters. Record the checks that ran and the versions they used. Mark sim, hardware, and screenshots as unverified when they were unavailable.
- Use the Hello photo App to connect the product surfaces. The reader writes Python, publishes with the CLI, runs it in Studio, answers a prompt, finds the pause in Timeline, and opens the saved result in Logbook. Verify this sequence against a compatible stack before publishing it as a tested walkthrough.

## Editorial references

- [Peridio Learn](https://docs.peridio.com/learn)
- [NumPy reference](https://numpy.org/doc/stable/reference/)
- [NumPy docstring guide](https://numpydoc.readthedocs.io/en/latest/format.html)
- [SciPy multidimensional image processing](https://docs.scipy.org/doc/scipy/tutorial/ndimage.html)
- [ASD-STE100 Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)
- [The Ducks Are in the Garage, by Cristian Dragomir](https://www.hackster.io/news/the-ducks-are-in-the-garage-9bb6137c1f4b)
