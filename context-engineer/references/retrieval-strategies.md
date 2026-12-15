
# Context Retrieval Strategies

## Goal

Retrieve the smallest sufficient set of trustworthy information for the current task.

## 1. Keyword Retrieval

Search exact terms, names, identifiers, paths and phrases.

Useful for:
- Error messages
- Package names
- Software versions
- File paths
- Ticket IDs

## 2. Semantic Retrieval

Use embeddings or semantic matching to find conceptually related information even when the wording differs.

Useful for:
- Broad questions
- Paraphrased concepts
- Related technical discussions

Important:
Semantic similarity does not prove that a record is true or applicable.

## 3. Metadata Filtering

Filter information using:
- Project
- Memory type
- Date range
- Lifecycle status
- Source
- Access permissions

## 4. Hybrid Retrieval

Combine:
- Keyword search
- Semantic search
- Metadata filtering

Then rank the retrieved results according to relevance and reliability.

## Retrieval Workflow

1. Understand the current objective.
2. Identify the required information.
3. Apply access-control filters.
4. Retrieve candidate records.
5. Rank records by relevance and reliability.
6. Identify conflicts and outdated information.
7. Return only relevant context.
8. Include provenance for important claims.

## Ranking Considerations

Consider:
- Semantic relevance
- Exact keyword matches
- Recency
- Source reliability
- Explicit user confirmation
- Project relevance
- Memory lifecycle status

Do not use a similarity score as a truth score.

## Retrieval Output

For every important retrieved record, provide:

- Content
- Source ID
- Timestamp
- Status
- Confidence or evidence status
- Reason for retrieval

## Failure Handling

If no reliable context is found:
- State that the information is unavailable.
- Ask for missing information if necessary.
- Never invent memories.

If records conflict:
- Present the conflict.
- Preserve both records if unresolved.
- Ask for clarification when necessary.
