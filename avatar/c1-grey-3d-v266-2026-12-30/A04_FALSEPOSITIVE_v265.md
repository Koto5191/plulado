# A04 false-positive v265

Extractor unchanged. Recognizable different values: mismatch for spec_terms_present and no_unverified_claimed_verified; a04_individual and separation have no recognizable different value (not_found, not mismatch). Normal and different statements coexisting, in either order, and contradictory statements all extract the normal value (match), so the different statement is masked. Unrelated context containing trigger words is extracted as if it were the record state (separation: rooms separated by a wall gives separated). Input text and extracted value recorded per case. Originals unchanged. A04 individual not completed; A06 limited pass maintained; A13 unresolved; formal adoption pending.

- spec_terms_present, recognizable_different, source_confirmed, yes, unconfirmed, mismatch, two source items unconfirmed
- spec_terms_present, coexist_normal_first, source_confirmed, yes, source_confirmed, match, spec_terms_present: source_confirmed / two source items unconfirmed
- spec_terms_present, coexist_different_first, source_confirmed, yes, source_confirmed, match, two source items unconfirmed / spec_terms_present: source_confirmed
- spec_terms_present, contradictory, source_confirmed, yes, source_confirmed, match, spec_terms_present: source_confirmed. However, two source items unconfirmed.
- spec_terms_present, unrelated_context, source_confirmed, yes, unconfirmed, mismatch, In an unrelated report, two source items unconfirmed were mentioned.
- no_unverified_claimed_verified, recognizable_different, source_unconfirmed, yes, unconfirmed, mismatch, two source items unconfirmed
- no_unverified_claimed_verified, coexist_normal_first, source_unconfirmed, yes, source_unconfirmed, match, no_unverified_claimed_verified: source_unconfirmed / two source items unconfirmed
- no_unverified_claimed_verified, coexist_different_first, source_unconfirmed, yes, source_unconfirmed, match, two source items unconfirmed / no_unverified_claimed_verified: source_unconfirmed
- no_unverified_claimed_verified, contradictory, source_unconfirmed, yes, source_unconfirmed, match, no_unverified_claimed_verified: source_unconfirmed. However, two source items unconfirmed.
- no_unverified_claimed_verified, unrelated_context, source_unconfirmed, yes, unconfirmed, mismatch, In an unrelated report, two source items unconfirmed were mentioned.
- a04_individual, recognizable_different, not_completed, no, not_found, not_found, individual confirmation completed
- a04_individual, coexist_normal_first, not_completed, no, not_completed, match, individual: not completed / individual confirmation completed
- a04_individual, coexist_different_first, not_completed, no, not_completed, match, individual confirmation completed / individual: not completed
- a04_individual, contradictory, not_completed, no, not_completed, match, individual: not completed. However, individual confirmation completed.
- a04_individual, unrelated_context, not_completed, yes, not_completed, match, In an unrelated report, individual confirmation not completed was mentioned.
- separation, recognizable_different, separated, no, not_found, not_found, automatic and individual are merged
- separation, coexist_normal_first, separated, no, separated, match, separated / not separated
- separation, coexist_different_first, separated, no, separated, match, not separated / separated
- separation, contradictory, separated, no, separated, match, The records are separated. However, they are not separated.
- separation, unrelated_context, separated, yes, separated, match, The two rooms are separated by a wall.
