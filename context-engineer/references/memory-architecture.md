
# Memory Architecture

## Purpose

Organize information so an AI agent can retain useful state across interactions and retrieve it when needed.

## 1. Working Memory

Information needed for the immediate task.

Examples:
- Current objective
- Active constraints
- Recent tool results
- Immediate next steps

Working memory is short-lived and should be refreshed as the task changes.

## 2. Episodic Memory

Records of events and interactions.

Examples:
- A deployment failed after a configuration change.
- A user selected a particular implementation.
- A test was executed and produced a specific result.

Store event time and source when available.

Do not turn an individual event into a universal rule.

## 3. Semantic Memory

Stable facts and relationships.

Examples:
- A project uses Python.
- A service depends on PostgreSQL.
- A component communicates with an MCP server.

Semantic memories should retain confidence, provenance and status.

## 4. Procedural Memory

Reusable methods and workflows.

Examples:
- Steps for running a test suite.
- A deployment checklist.
- A standard incident-response procedure.

Procedures should include prerequisites, permissions and limitations.

## Memory Lifecycle

A useful lifecycle consists of:

1. Candidate: Extracted but not yet validated.
2. Active: Supported and currently relevant.
3. Superseded: Replaced by a newer decision or fact.
4. Expired: No longer valid.
5. Archived: Retained for historical reference.

Do not silently delete a record when a new statement conflicts with it.

Mark the old record as superseded only when replacement is clear.

## Memory Metadata

Each record may contain:

- Unique ID
- Memory type
- Content
- Source
- Created timestamp
- Updated timestamp
- Confidence
- Evidence status
- Lifecycle status
- Expiration date
- Related memory IDs

## Memory Consolidation

Consolidation means merging related records while preserving their sources and differences.

Before consolidating:

1. Verify that records refer to the same entity.
2. Preserve different time periods and versions.
3. Keep unresolved disagreements explicit.
4. Retain references to original records.

## Memory Retrieval

Retrieve memories based on:
- Current task relevance
- Source quality
- Lifecycle status
- Time
- Access permissions

Do not retrieve information based on recency alone.
