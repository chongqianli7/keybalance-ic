# Keybalance

**Intelligent Contracts · GenLayer Studionet** · [Contract](contracts/main.py) · [Recorded transactions](evidence.json) · [Tests](test_rules.py)

A designer sets the high pole of an agreement scale. Independent validators decide which statements point toward it and which must be reverse scored before any answers are accepted. The designer cannot silently choose the sign of a response after seeing the distribution.

## Integrate

Deploy the Python source in GenLayer Studio with no constructor arguments or use the recorded deployment. Wait for consensus before each dependent write.

1. As designer, call `design(1, "Ease of finding books in the library")`. Choose numbers from 1 to 9999. The construct is public.
2. Call `item(key, 0, "I find the books I need with ease.")` and `item(key, 1, "Locating the books I want is difficult for me.")`. Revision is the current item count. Validators determine direction relative to the stated construct and whether a same-direction paraphrase would double-weight an existing item. Unrelated, compound, copied and unclear items revert. Opposite wording may form a pair.
3. `seal(key, 2)` requires a nonempty equal count in both directions. The frozen instrument supports two to eight items. It cannot be edited or reopened.
4. Respondents call `respond(key, "51")` or `respond(key, "24")` from different wallets. Use one digit per item in order, from 1 (strongly disagree) to 5 (strongly agree). Direct items add the digit and reverse items add six minus the digit. These examples score 10 and 4. The aggregate has count 2, sum 14 and one entry in each corresponding bin.

## Consumer guarantees

Read the frozen order before collecting answers. The form stores counts by total and a sum. A receipt at `vote/<key>/<lowercase wallet>` prevents repeat answers from the same address. Without independent semantic keying, consumers must trust the survey operator’s interpretation of direction and duplicate wording. A balanced key cannot establish construct validity, honest sampling or comparability across different forms. No clinical use. Responses and transaction inputs are public. Use only synthetic or non-sensitive data. A wallet is not a unique person.

## Check the deployment

- Contract `0xdf07f528d254852b6CD8102BF5e2500b8a7Ed726`
- Example key `0x6eb7773c133371ee192c2ce1ebac6682d922b3b6/1`
- Deployment `0x0dac89d3515610cef12afae3ed1d2c43bfd3a96c7a9fcb36f8a70e5c4028b098`

Call `inspect_record(key)` and parse its JSON string. A missing record returns `{}`. Keys use the lowercase creator address, a slash and the decimal record number. [Evidence](evidence.json) includes the exact arguments, senders, finalized transaction hashes and successive example states at capture time. Two wallets submit opposite response patterns. The stored bins are 4 and 10, one each, with a total of 14.

## Consensus and tests

Each validator reads the untrusted prose and must supply an exact excerpt of at least four characters. The contract checks the excerpt locally and projects the reading onto ordered categorical fields before strict equality. Different excerpts can agree. A malformed reading or lack of agreement cannot authorize a fallback write. An excerpt checks provenance only. Models can still misinterpret ambiguity or follow adversarial wording. No external facts are verified.

Run `python -m unittest -v` with Python 3.11 or newer. The tests load the actual contract with an in-memory storage and VM substitute. Fixture readings isolate deterministic rules and failure paths. They do not simulate validator agreement. The recorded network executions are separate.
