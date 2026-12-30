# SUI POST-QUANTUM IMPLEMENTATION VERIFICATION — machine-generated 2026-12-27 07:26 UTC

Sui documentation confirms that ML-DSA-65 transaction signatures are accepted on mainnet from protocol version 145. ML-DSA-65 is the NIST FIPS-204 category-3 lattice scheme. Users can create new ML-DSA addresses, use ML-DSA in multisig, or keep an existing address while letting an ML-DSA key sign for it through address aliases. Sui says hardware/HSM compatibility has been verified and Ledger has shipped initial ML-DSA support.

Costs/caveats: signatures are large (~3.3KB plus ~1.9KB public key, around 54x Ed25519 serialized size) and migration is optional; existing exposed classical keys remain vulnerable unless users rotate.

Trading relevance: this is stronger implementation evidence than a mere roadmap. SUI is a legitimate cryptographic-agility beneficiary, but market recognition may lag because the protection is optional and does not automatically rescue existing keys. This supports keeping SUI in the specialist universe, but does not by itself justify immediate entry without price acceptance.
