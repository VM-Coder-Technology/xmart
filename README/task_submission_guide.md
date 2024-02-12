# Task Submission Guide

Follow these steps to successfully submit your task:

## 1. Getting Started

- When an issue is assigned to you, change the issue status from "New" to "In Progress."

## 2. Create Feature Branch

- Create a feature branch from the development branch using the format your_name/issue_no_feature_name.

## 3. Code Development

- Start developing your code locally.
- Before submitting the code, run the pre-commit command.

## 4. Pushing Code

- Use Git commands to push the code to your feature branch.

## 5. Create Pull Request

- Create a pull request from your feature branch to the development branch.
- Update the labels according to issue labels.
- In the "Development" section, attach the issue to link your PR to the issue on the board.
- Update the PR template with necessary details, including the link to the related issue.

## 6. Code Review

- In the review section, add a minimum of 2 reviewers for your code.
- Wait for the PR to be approved.
- If your PR is under review, update the issue status to "Under Review."

## 7. CI Checks

- Ensure all CI checks related to code quality and migration pass.
  - If code quality checks fail locally, run the `pre-commit run --all-files` command again and push the code.
  - If migration CI fails, connect with the backend developer.

## 8. Merge

- Once all checks pass and the PR is approved, merge the pull request using the "Squash and Merge" button.
- Delete your feature branch.
- Update your development branch locally to pull the latest changes.

## 9. Update Issue Board

- In the issue board, update the status of the issue to "Ready for Stage."

## 10. Stage Branch

- In the pull request created from development to the stage branch, add the links to the issues you just solved in the PR template.
- Attach the issue link in the "Development" section.

Following these steps will ensure a smooth submission process for you task.
