---
name: Daily Log
description: Document your progress for the 100DaysOfCode challenge.
title: "Day XX: Brief summary"
labels:
  - daily-log
body:
  - type: markdown
    attributes:
      value: |
        Tell us about your progress today. Fill in each section to keep your streak alive!
  - type: textarea
    id: progress
    attributes:
      label: Progress
      description: What did you work on or complete today?
      placeholder: "Built a CRUD API endpoint for tracking entries."
    validations:
      required: true
  - type: textarea
    id: learned
    attributes:
      label: Learned
      description: What stood out or clicked for you today?
      placeholder: "Understood the difference between optimistic and pessimistic locking."
    validations:
      required: true
  - type: textarea
    id: next_steps
    attributes:
      label: Next Steps
      description: What do you plan to tackle tomorrow?
      placeholder: "Refactor the authentication middleware and add tests."
    validations:
      required: true
