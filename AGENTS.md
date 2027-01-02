# Rules for agents

Read this, then [docs/PLAN.md](docs/PLAN.md), then only the files that your package names.

1. **One package at a time:** the first one in the roadmap whose needs are met and that the owner has released.
2. **Only Kravo, own work only.** No other language, no outside package, no copied code. Ideas and formulas that were published are fine when a comment names them.
3. **Write the test that ends the package first,** then the code.
4. **Look at the picture** before you say that it is right. Never replace an expected picture only to get green.
5. **Measure, do not guess.** A change for speed comes with numbers before and after.
6. **Ask the owner** before you add a word to the language, drop a feature or change stored data.
7. **Be honest when you hand over:** what is done, what failed, what nobody has checked, what comes next. Write it into the plan. Nothing "runs on a phone" that nobody tried on one.
8. **Commits are the owner's:** author and committer are TearTyr. No co-author lines, no links to or names of AI tools.
9. Never commit keys, drawings, or brushes that belong to others.
10. At the top of a `.kv` file stand only constants and functions. State lives in models.
11. **No value may have the name of a function of its file, or `text`,** in a function or a test. Kravo then overwrites the function, for everybody, until the program ends.
