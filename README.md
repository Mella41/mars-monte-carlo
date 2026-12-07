# Landing on Mars with Monte Carlo

An interactive lesson for EngPhys 2NM4 at McMaster University. It explains how NASA estimates where a rover will land by simulating the entry thousands of times with slightly different conditions.

**Open the lesson:** https://mella41.github.io/mars-monte-carlo/

You work through ten short missions. Each one asks you to predict what will happen, then you test it on a live simulation. The topics are:

1. Turning uniform random numbers into Gaussian inputs (Box–Muller)
2. Flying one entry trajectory with RK4
3. Building the 3σ landing ellipse from thousands of landings
4. How the error shrinks as σ/√N, and how to report a confidence interval
5. Latin hypercube sampling
6. Onboard guidance and how Monte Carlo tunes it
7. What goes wrong with bad inputs or too few samples
8. When Monte Carlo is the right tool, and when error propagation or another method is better
9. How to set up your own Monte Carlo analysis, including choosing N

It takes about 20 minutes. The page is a single HTML file with no build step and no dependencies. The music and sound effects are generated in the browser, so there are no audio files.

## Files

- `index.html` is the whole lesson.
- `mc_landing.py` is the same simulation in about 30 lines of Python. It needs NumPy.

```
python mc_landing.py
```

## Notes

This is a simplified teaching model: a point mass entry, an exponential atmosphere, RK4 with 1 s steps, and a stylized crater map. It is not mission data.

Made by Basmalah Abdulmajeed.
