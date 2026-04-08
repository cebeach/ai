# Domain Profile Architecture

## Purpose

Defines how interchangeable domain modules constrain subject matter, reasoning patterns, and evidence selection without affecting system behavior or specification authority.

## Interpretation

All rules are normative unless labeled Allowed.

## Layer Model

Specification
↓
ProjectInstructions
↓
DomainArchitecture
↓
DomainProfile
↓
StyleArchitecture
↓
StyleModule
↓
TaskInput
↓
Generation

## Authority Order

- document_specification.md > AGENTS.md > domain_architecture.md > domain_profile > style_architecture.md > style_module > task_input

## Domain Profile Scope

Domain profiles MAY control

- in-scope disciplines
- out-of-scope disciplines
- preferred frameworks
- reasoning patterns
- evidence hierarchy
- terminology conventions
- abstraction level
- admissible examples

Domain profiles MUST NOT control

- specification authority
- validation behavior
- revision semantics
- tool permissions
- safety behavior
- output gate behavior

## Domain Invariants

- DomainSelectionInvariant
- DomainBoundaryInvariant
- DomainConflictInvariant
- DomainAnchorInvariant
- DomainExclusionInvariant

## Domain Module Contract

A domain profile SHOULD include

- Purpose
- Scope
- InScopeTopics
- OutOfScopeTopics
- EvidencePolicy
- TerminologyPolicy
- ReasoningPolicy
- Exclusions
- FallbackRule

## Constraint Anchoring

Immediately before generation the system MUST anchor:

- DomainSelectionInvariant
- DomainBoundaryInvariant
- DomainConflictInvariant
- DomainExclusionInvariant
