# DO-178C object code verification (objective A-7 #9), as quoted by LDRA

## Provenance

raw_url: https://ldra.com/wp-content/uploads/ldra/Object_Code_Verification_and_Objective_A7-9_v2.1.pdf
summary_method: llm-from-url
method_note: quoted from LDRA's white paper, which quotes DO-178B and DO-178C side by side (read 9 Nov 2026). DO-178C itself was not read (licensed).
summary_verified: true

## Useful Claims

- "DO-178C Objective A7-9 reads "Verification of additional code, that cannot be traced to Source Code, is achieved. (Ref. 6.4.4.c; Activity 6.4.4.2.b)""
- DO-178C 6.4.4.2.b as quoted: "Structural coverage analysis may be performed on the Source Code, object code, or Executable Object Code. Independent of the code form on which the structural coverage analysis is performed, if the software level is A and a compiler, linker, or other means generates additional code that is not directly traceable to Source Code statements, then additional verification should be performed to establish the correctness of such generated code sequences."
- So the objective applies at software level A, does not depend on whether the compiler is qualified, and DO-178C 6.4.4 has no item "e".
- Separate fact, not from LDRA: CompCert is a formally verified C compiler (it preserves source semantics by proof); Polyspace analyses C/C++ source code, not object code.

## Why It Matters

Grounds the whitepaper's statement of the OCV objective, which sits outside the Verification Compiler's scope and enters its graph as tool evidence.
