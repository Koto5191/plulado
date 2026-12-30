# A04 uncertainty v266

Inventory of v263-v265 extractor behaviour and remaining uncertainty. The extractor checks substring presence, not meaning or topic. match means the extractor returned the expected value; it does not guarantee whole-text consistency or absence of contradiction. mismatch means a different recognized value was returned; unrelated text can produce it. not_found means no recognized value; missing, ambiguous, and unrecognized phrasing are indistinguishable. Coexisting or contradictory different statements are masked by the normal value. Unrelated trigger text is extracted as record state. Extracted results and source-record facts are recorded in separate rows. Extractor unchanged; originals unchanged. A04 individual not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.

- meaning, match, extractor returned the expected value, does not prove the whole text is consistent, on-topic, or free of contradictory statements, string presence only
- meaning, mismatch, extractor returned a different recognized value, does not by itself prove the record state changed; unrelated text can produce it, string presence only
- meaning, not_found, extractor recognized no value, does not prove absence of a state; unrecognized phrasing also gives not_found, string presence only
- meaning, history_consistent, three extracted values equal explicit expected history, does not prove source records are correct or complete, extracted values only
- behaviour, v263 mutation detection, 4/4 mutated copies gave mismatch, in-memory copies; some mutations extracted not_found, priority456-a04-mutation.csv
- behaviour, v264 normal cases, 4/4 match, copy-file read-back, priority457-a04-extract.csv
- behaviour, v264 different cases, spec_terms_present=mismatch, no_unverified_claimed_verified=not_found, a04_individual=not_found, separation=not_found, only spec_terms_present recognized as mismatch, priority457-a04-extract.csv
- behaviour, v264 missing/ambiguous, 8/8 not_found, missing and ambiguous are indistinguishable, priority457-a04-extract.csv
- behaviour, v265 recognizable different, spec_terms_present=mismatch, no_unverified_claimed_verified=mismatch, a04_individual=not_found, separation=not_found, a04_individual and separation have no recognizable different value, priority458-a04-falsepositive.csv
- behaviour, v265 coexistence/contradiction masking, 12/12 match, different/contradictory statement is hidden; match does not mean no contradiction, priority458-a04-falsepositive.csv
- false_detection_example, spec_terms_present, extracted=unconfirmed result=mismatch, unrelated text extracted as record state; extracted result is not a source-record fact, In an unrelated report, two source items unconfirmed were mentioned.
- false_detection_example, no_unverified_claimed_verified, extracted=unconfirmed result=mismatch, unrelated text extracted as record state; extracted result is not a source-record fact, In an unrelated report, two source items unconfirmed were mentioned.
- false_detection_example, a04_individual, extracted=not_completed result=match, unrelated text extracted as record state; extracted result is not a source-record fact, In an unrelated report, individual confirmation not completed was mentioned.
- false_detection_example, separation, extracted=separated result=match, unrelated text extracted as record state; extracted result is not a source-record fact, The two rooms are separated by a wall.
- separation, extracted result, value returned by substring extractor, not a fact about the source record by itself, extractor output
- separation, source-record fact, what v258/v259/v260 records themselves state, read directly, requires reading the records, not only extractor output, A04_STATUS_v258.md / A04_SOURCE_v259.md / A04_STATE_v260.md
- unconfirmed, a04_individual, individual confirmation not completed, not passed, record state
- unconfirmed, no_unverified_claimed_verified, source_unconfirmed, not source-confirmed, record state
- unconfirmed, a13_labels, seven label mismatches unresolved, neither label declared correct; formal adoption pending, record state
