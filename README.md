# Reciprocal Rank Fusion

Created and owned by Shoukhin.

Combine independent ranked search result lists using weighted reciprocal rank fusion with exact rational scores.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "rank_constant": 60,
  "k": 3,
  "rankings": [
    {
      "id": "lexical",
      "weight": 1,
      "documents": [
        "a",
        "b"
      ]
    },
    {
      "id": "vector",
      "weight": 1,
      "documents": [
        "b",
        "c"
      ]
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the calculation completed; invalid input exits 2.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Unique ranking IDs with positive integer weights and unique document IDs in rank order, positive rank constant and result cutoff. |
| Output | Combined document ranks, exact rational fusion scores and number of supporting ranking lists. |
| Limitations | Rank-based fusion only, not lexical or embedding retrieval, relevance certification or learned ranking. Caller must use consistent document identities. Ties resolve by document ID. |

Use synthetic or authorized inputs. Review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Rag #Search #InformationRetrieval #RankFusion #HybridSearch #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.
