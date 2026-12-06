# Project Evolution Notes

## Why I Changed the Direction of the Project

When I first started building Policy Companion, the goal was fairly simple: create a quick and practical way to access policy resources.

As development progressed, I realized that the biggest challenge in operational environments is not finding the policy itself. It's finding the right information at the right time.

That led me to rethink the project and focus on search, operational updates, and future scalability.

---

## Simplifying Policy Pages

One of the first decisions was to simplify all policy categories.

The Notes section was removed to keep policy pages clean and focused on the information reviewers actually need during day-to-day operations.

Each policy now follows the same structure:

- KB Link
- Urgent Guidance
- QA Contact

The goal is consistency and faster access to resources.

---

## Moving Towards a Search-First Experience

Originally, the application relied on navigating through policy categories.

While that works for small amounts of content, it becomes less practical as the platform grows.

The new direction is to make search the main way users interact with the application.

### Phase 1

Search policy names and return:

- KB Link
- Urgent Guidance
- QA Contact

Example:

Search: Adult

Results:

- Adult KB Link
- Adult Urgent Guidance
- Adult QA Contact

### Future Vision

Search will eventually cover:

- Policies
- Calibrations
- Policy Updates
- Operational Alerts
- Announcements

The idea is simple:

Instead of navigating through multiple pages, users should be able to search for a topic and immediately find everything related to it.

---

## Centralizing Alerts & Updates

Another important change was removing Calibrations from individual policy pages.

Rather than spreading operational information across the application, all updates will live in a dedicated Alerts & Updates section.

Structure:

Alerts & Updates

├── Calibrations

├── Policy Updates

├── Operational Alerts

└── Announcements

This makes content easier to maintain and supports future search functionality.

---

## Thinking Beyond JSON Files

The current version uses JSON files because they are simple and ideal for development.

However, I wanted to design the project in a way that could realistically evolve into an enterprise solution.

For that reason, I started planning a repository layer between the application and the data source.

Today:

Policy Companion

↓

JSON Files

Future:

Policy Companion

↓

Repository Layer

↓

SharePoint Lists

This approach allows the application to change data sources without redesigning the entire project.

---

## Future QA Contribution Model

One idea I would like to explore is allowing QA teams to contribute content directly.

Potential scenarios include:

- Publishing calibration notices
- Creating operational alerts
- Sharing policy updates
- Posting announcements

In a real environment, this could be managed through SharePoint forms, approval workflows, or automated processes.

---

## Testing Focus

As the project evolves, testing becomes increasingly important.

The Search feature will be the main focus for future test cases because it introduces more realistic QA scenarios than static content pages.

Examples include:

- Search existing policy
- Search partial keyword
- Search invalid keyword
- Empty search
- Duplicate results
- Cross-category search

This will help demonstrate both product thinking and quality assurance practices.

---

## Final Goal

Policy Companion is no longer just a collection of policy links.

The long-term vision is to build a centralized operational knowledge hub where reviewers and QA teams can quickly access guidance, updates, calibrations and operational resources through a single search experience.

More importantly, the project is helping me practice technical problem solving, QA thinking, documentation and solution design while learning new technologies along the way.
