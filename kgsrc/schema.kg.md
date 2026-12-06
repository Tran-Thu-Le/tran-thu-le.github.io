---
kg: 0.3
---

Schema of the blog: node types, link types, tag keys and the topic list.
To extend: add a new `@node <Type>` (capitalised) or a new `@node <topic>` under "Topics".

# Node types

@node Concept
- label: Concept

@node Example
- label: Example

@node Warning
- label: Warning

@node Post
- label: Post

@node Topic
- label: Topic

# Link types

@link needs
- label: Needs
- inverse: needed-by
- dag: true

@link part-of
- label: Part of
- inverse: parts
- dag: true

# Tag keys (documented here; used as `- key: value` attributes)

@node tag-date
- label: date
- type: Concept

ISO date `YYYY-MM-DD` of the post or of the node.

@node tag-topics
- label: topics
- type: Concept

List of topic names declared in the Topics section.

@node tag-folder
- label: folder
- type: Concept

Path of the post in the Notes tree, e.g. `Theoretical Mathematics/Set theory`.

@node tag-source
- label: source
- type: Concept

Where the knowledge comes from (book, paper, URL, lecture).

@node tag-level
- label: level
- type: Concept

One of: intro, intermediate, advanced.

@node tag-status
- label: status
- type: Concept

One of: draft, stable.

@node tag-highlight
- label: highlight
- type: Concept

Set to `yes` to list the post under the HIGHLIGHTS tab.

# Topics

A post/node lists topics with `- topics: (maths, code)`. The build script checks each against the Topic nodes below.

@node maths
- label: Maths
- type: Topic

@node code
- label: Code
- type: Topic

@node ai
- label: AI
- type: Topic

@node research
- label: Research
- type: Topic

@node teaching
- label: Teaching
- type: Topic
