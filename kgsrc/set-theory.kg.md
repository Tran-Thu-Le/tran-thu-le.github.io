---
kg: 0.3
use:
- schema
---

# Set theory: from elements to predicates

@node set-theory
- label: Set theory, first steps
- type: Post
- date: 2026-12-06
- source: lecture notes
- level: intro
- status: draft
- highlight: yes
- folder: Theoretical Mathematics/Set theory
- topics: (maths)

A short KING Markdown demo: each node is a piece of knowledge with tags and links. Switch the view to see nodes, tags and dependencies.

## 1. Membership

@node membership
- label: Membership and subsets
- type: Concept
- date: 2026-12-06
- source: lecture notes
- level: intro
- topics: (maths)

We write $x \in A$ if $x$ is an element of $A$. Take $A = \{1,2\}$: then $1 \in A$ and $3 \notin A$.

$$A \subseteq B \iff \forall x\,(x \in A \Rightarrow x \in B).$$

@node membership-vs-subset
- label: In vs. subset
- type: Warning
- date: 2026-12-06
- level: intro
- link needs: (membership)
- topics: (maths)

Do not confuse $\in$ with $\subseteq$: $1 \in A$ but $\{1\} \subseteq A$. If $B=\{\{1\},2\}$ then $\{1\}\in B$.

## 2. Equality and operations

@node equality
- label: Equality of sets
- type: Concept
- date: 2026-12-06
- level: intro
- link needs: (membership)
- topics: (maths)

$$A = B \iff (A \subseteq B \text{ and } B \subseteq A).$$

To prove two sets equal, prove both inclusions.

@node operations
- label: Union, intersection, difference
- type: Concept
- date: 2026-12-06
- source: lecture notes
- level: intro
- link needs: (membership)
- topics: (maths)

For $A=\{1,2,3\}$, $B=\{3,4\}$:
- $A\cap B=\{3\}$
- $A\cup B=\{1,2,3,4\}$
- $A\setminus B=\{1,2\}$, and $B\setminus A=\{4\}$ (difference is not commutative).

## 3. Predicates

@node predicate-sets
- label: Sets defined by predicates
- type: Concept
- date: 2026-12-06
- level: intermediate
- link needs: (operations, equality)
- topics: (maths)

For a predicate $P$ on a universe $U$:
$$\{x \in U \mid P(x)\}.$$
Intersection of predicates gives intersection of sets:
$$\{x\in U\mid P(x)\}\cap\{x\in U\mid Q(x)\}=\{x\in U\mid P(x)\land Q(x)\}.$$

@node multiples-of-six
- label: Multiples of 6
- type: Example
- date: 2026-12-06
- level: intermediate
- link needs: (predicate-sets)
- topics: (maths, teaching)

In $U=\{1,\dots,12\}$: even $\cap$ divisible by 3 $=\{6,12\}$.
