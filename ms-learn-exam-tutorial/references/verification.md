# Verification: run it before claiming it

Compiling and reading code is not verification. Every defect below passed both.

## Running without cloud resources

Work in the scratchpad, never inside the tutorial output folder. Do not create cloud resources unless the user asks.

| Technology | Local way | Watch for |
|---|---|---|
| PostgreSQL, pgvector | venv with `pip install pgserver "psycopg[binary,pool]"`; `pgserver.get_server(<empty dir>).get_uri()` | older pgvector than Azure; planner choices and timings can differ |
| Cosmos DB, Redis, Service Bus, Storage | the official emulator or a container, if Docker is running | emulator lacks some features; say which |
| Python apps | run against the local engine by replacing only the connect function | never edit the reader's code to make it pass |
| `az`, `kubectl`, Bicep | `--help`, `--dry-run`, `bicep build` | checks flags, not behaviour |

If nothing local exists, say so in the report and mark outcomes `[autor: niezweryfikowane]`. Installing a package from a registry goes into a throwaway venv.

What to run: every exercise script in order, including the "zepsuj to" variant, and every query or script of the lab. Extract the code from the finished tutorial, not from a draft copy, so that what you test is what the reader pastes. Label observed numbers `[autor: zmierzone lokalnie]` and name the engine version once in the header.

## Defects already found (check each that applies)

Lab and unit material from Microsoft:

- A data generator using an uncorrelated subquery with `random()` gives the same value on every row. Count distinct values after loading.
- Prose says one vector dimension, SQL and data files use another. Count the numbers in the data files.
- Sample data too small for the index or feature it demonstrates (documented minimum row counts).
- Synthetic vectors make similarity results meaningless. Look at what a query really returns.
- A filter combined with an ANN index returns fewer rows than `LIMIT`. Count rows, not only time.
- Unit code that cannot work: an index over the dimension limit, a Python list passed where the column type needs a cast.
- Deployment scripts open the firewall to `0.0.0.0-255.255.255.255`, or create another SKU than the text says. Read the script.

Our own exercises:

- A "compare two settings" task where both give the same output. Check that the outputs differ as described.
- An adapter that compiles and fails at run time (`Json` sends `json`; `jsonb @> ...` needs `Jsonb`).
- "Sprawdź" written from intention instead of output.
- "zepsuj to" that breaks nothing, or breaks with a different error than described.

Shell and cloud:

- Git Bash rewrites arguments that start with `/`: show `export MSYS_NO_PATHCONV=1`.
- Role assignments and firewall rules take minutes to apply: say so next to the command.
- Cost is the sum of everything the script creates, at the SKU it really creates.

Add a line here when a run finds a new kind of defect.
