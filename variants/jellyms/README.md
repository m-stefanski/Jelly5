# JellyMS

[Jelly5](https://github.com/02dnot/Jelly5) with extra features, under its own name so both can be installed. Not an official Jelly5 build.

## Branches

- `main`: upstream's, never committed to.
- `fix/*`, `feature/*`: one topic each, from `main`; these go upstream as pull requests.
- `jellyms`: `main`, the topics and this folder.

## A new upstream version

    git fetch upstream && git fetch . upstream/main:main
    git switch jellyms && git merge main

## A release

The version is upstream's plus a number from the tags. Tag first, so the build tested is the one released:

    git tag v0.9.1-ms.1
    JELLY5_VARIANT=jellyms app/scripts/build.sh --release

Test it on the console, then push the tag and publish `JellyMS-0.9.1-ms.1.zip`. If the test fails, delete the tag. Any other build is called `-dev`.

`make_images.py` draws the wordmark and the backgrounds.
