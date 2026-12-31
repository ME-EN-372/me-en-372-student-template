# Lab 7: Project studio, choose and model your component

The purpose, the decision you make and the deliverable, with its points, are in
the [Lab 7 handout](https://me-en-372.github.io/me-en-372-student-template/weeks/week-07/lab-7.html).
This page has the clicks: an Onshape document, the keys that let the AI
assistant in your team repository build in it, the issue where you ask for the
part, and the Canvas submission.

## Before the session

1. Sign in at [cad.onshape.com](https://cad.onshape.com) once. In Fall 2026 the
   invitation to the course's Onshape classroom went to each student's
   university email.
2. Accept the invitation to your team repository on GitHub.

## Set up the Onshape document and keys (one member, once)

1. In Onshape, **Create**, then **Document**, and name it after your product.
   **Share** it with your teammates (can edit), and copy its address from the
   browser bar.
2. Open the [Onshape developer portal](https://dev-portal.onshape.com/keys),
   **Create new API key**, give it read and write access, and copy the access
   key and the secret key. The secret key is shown only once.
3. In your team repository on GitHub: **Settings**, then **Secrets and
   variables**, then **Actions**, then **New repository secret**. Add
   `ONSHAPE_ACCESS_KEY` with the access key, and `ONSHAPE_SECRET_KEY` with the
   secret key. Leave the existing `CLAUDE_CODE_OAUTH_TOKEN` secret alone.

## Ask for the part

1. In the team repository, **Issues**, then **New issue**. Title it after the
   component, for example "Lab 7: sharpener crank shaft".
2. In the body, write `@claude`, the Onshape document's address, what the part
   is, and every dimension you measured with its units, and ask for each
   dimension as a named parameter. For example: "@claude build the crank shaft
   of our pencil sharpener in (address): a 6.0 mm round shaft, 62 mm long, with
   a 45 mm crank arm 8 mm wide and 3 mm thick at one end. Make each dimension a
   named parameter in millimeters." **Submit new issue.**
3. Wait for the reply in the issue. It ends with a shaded image of the part,
   and the part appears in your Onshape document.
4. Hold the part next to the image. Reply in the same issue with `@claude` and
   the largest difference to fix ("the crank arm is 50 mm, not 45 mm, and the
   shaft has a 0.5 mm fillet where it meets the arm"). Repeat at least three
   times.
5. Screenshot each version: the image in the reply, or the part in Onshape.
   A dimension you want to change yourself is in the feature list: double-click
   the feature and edit the parameter.

## Submit

1. On Canvas, open the Lab 7 submission.
2. Answer the component question, upload the three screenshots, paste the
   issue's address (copy it from the browser bar while the issue is open), and
   **Submit**.
