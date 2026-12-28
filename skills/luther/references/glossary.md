# Luther · Quipu master list

[62 glossary terms](https://github.com/andyfunke/rha-luther/blob/d6c5e876e632cf39d490dd60fbd1e2c8e31a2db5/agent/glossary.json) across [202 wiki topics](https://github.com/andyfunke/rha-luther/blob/d6c5e876e632cf39d490dd60fbd1e2c8e31a2db5/agent/graph.json). Each row starts with the complete key@revision. Append it to https://andyfunke.github.io/rha-luther/master.html# to locate the published passage when available. The section and row order are navigation aids. Follow the local link for the record. For Loom the wiki pin selects wiki_edition, while the default record is the development guide.

## Situations

Edit the tab-indented bullets here. Each path gives the reason to read a subject. A question mark gives examples, + requires both clues, | separates variants, ! excludes a reading @ points to an exact local edition and = binds a field to the distinctions it supports. Read the source to preserve literal tabs.

```text
<!-- situations -->
- Construction
	- How do I turn an idea into something buildable?
		- Key decisions remain open. Start with the intended result and work back to the first decision.
			- ? get started | have an idea | my idea | where do i start | where to start | turn an idea | rough idea | start a project | where do i begin | rough sketch | where should i begin
			- ! dinner | recipe | vacation
			- @ workshop luther:e81bbae572e7c2d27964@c8a3dbea44346bc9ed94080852abba9f63c2d7303882663702cdd164e20425b3
			- @ daedalus luther:c057cb781df32d151b51@18cce6e5b31df198deac31d72a37ee43b258c796e6e0acefdc5b933b4cc609f3
			- @ specgen luther:2d91dd0f918ec60da595@c5cb812ab163097d95d24aca0d9ca483a3c7b9875eb023fb8263338a3ac67d1f
			- @ rha-techno-workshop luther:0eeb8a0fbf6e527bbab6@93b55b45b9374cf786665a1c8f44f2e4b58f3e0feaefee60eaf13280ddbd5006
	- Can the whole undertaking run in one pass?
		- Check whether the commission and its acceptance conditions are settled before suggesting one-shot construction.
			- ? one shot | one go | end to end | build it for me | generate the code | whole app | single pass | build automatically
			- @ factory luther:33f00a99400d73efcf59@b1da84944c641289f8e602e3eb62ebe5f6f4c783cfca62cb6ed7f8f88d0794f4
			- @ constellation luther:1fc2aa73c7b4514379a6@611404d7bd980956a52bdf212e97f9f920edcbbc9df930272c22c0b0bd315585
			- @ rail luther:d43fb3d27b27e19d9e35@3dd7594e7cc916d8bf15734db44569e2d63cc37f5214fa2da5ae4a6ba23d0d67
			- @ codegen luther:6c6fa535489567d0f069@a6e93077a94692361bf187f9935fb34b49ada7fd86a8dabf614f9d80815edcc7
	- How would two people agree on what to build?
		- Find a pair of incompatible results that the current wording would allow.
			- ? requirements | acceptance criteria | write a spec | make it precise | what counts as done | turn this into a spec | vague spec | different interpretations | what does done mean
			- @ jacquard luther:cd87aa4b2bb6f5565583@be8dd9e78337c50bd516268d057023349f99d040ff75cff14b274160da07854d
			- @ row luther:6b72323226d0e1c8082d@6e59042ecc4f308602911ccd796bef022dfdf7336ec8aeedfc05b3e89ef6f1d4
			- @ obligation luther:2e94c2f3b3777afe98bb@ac9fedc285a6c469f0effe6588f37b872f3cb30a5e2c33cef9c8e74bd0c94e0e
			- @ contract luther:708913c22e16a75b335b@2ec001a7ba3329fbe80452a227b513bd6853f524cb1615beeb329e2265bf2241
			- @ legis luther:f0221973ca2b738b358f@c87454cff156fa1bd7dc51a1748f80a9f934c3b84c6314ab9d7ed5d2c9218c9f
			- @ janus luther:8d5f0291cf8976c025b6@f2f2bcfec1966b0d1d6d7884dbb1d93ebe541f7ba88f26d301a5c30198453c17
- Verification
	- Which failure might we have missed?
		- Vary one premise that can change the outcome while preserving the apparent success.
			- ? edge cases | what am i missing | what did we miss | what could go wrong | missing cases | prove it wrong | break my assumptions | blind spot | untested | missing scenario
			- @ hecate luther:737829f35054a6255a99@ae515498567f2185cacbd645cdee80c2807ca19d511e681cd48e3fd4c54449a2
			- @ enumerate luther:32ccfcefbf0538613cd0@822f8917563aae42f465a231204bb380e0c0a73d32c46cd6b28ba28e903fc17b
			- @ negative luther:a5eb9ffcfb8a7d976611@43ab18e897a4c8d232282e3f94c9a90244d4ed978934b39e66a8c55f1d66949e
			- @ testgen luther:d03445d67efa4d7da7d6@affb2c72463ace5b1c384acc94853eb7a466fcf91209b6a5d63e8d142378f08e
			- @ counterexample luther:00dd9323102df47ac400@c226fff99a477e89caf41053c2c8762170975ab969c0829de2ca6352083d588a
			- @ admission luther:413135cc96c3a3137bb9@7b77c7b0f78863e39770f4d8911d6f7b223b714eb0d926eed55304db7efd48c5
	- Do the checks teach us anything different?
		- Compare the failures each check can detect before dropping repetitions.
			- ? redundant | redundancy | repetition | simplify this | remove duplicates | duplicate tests | too many tests | same thing | same distinction | overlapping checks | repetitive tests
			- @ megistus luther:15b9d4cd024a3aa6df1f@4eb18fe22e636b1ac9afbb85e9ba339132f792f7d43cd1edf32ac22750f55d9d
			- @ reduction luther:b54d61a6820dbc5d311e@c7e36241eced8d578d6369e4baddf2af123cb04c6936492b3826f47ba674ff95
			- @ lower luther:0cfc64677fcd9a5f918e@d1844b4cf81dac72a3146448c0fc9d3a78f60ecb2f5f20ae0b4d05d109c91614
			- @ mechanical-composition luther:fcb786be3dc5a36bbcf6@868548ea818bfe514c85cb7c32e9e9be405a2eef207811c64649bde506ada2bb
			- @ archimedes luther:96319f355f8fa0166438@d154e0513980581d32a6b3cc240363b46d7f1f59664ca57528e8eee41d9d6d7b
			- @ minimum-suite luther:6dd1b225efb16b079b99@61bdf506e43361eaa7d4a86d711f54d286b134ed035f99327affeccea8af6938
			- @ reduce-cases luther:4232a0d525b42e242c1a@d99481350cb53129699e6135b568006d1ae19ff30cf973884abd352e25fccdaa
	- What separates these alternatives?
		- Find an observation on which the plausible explanations disagree. Preserve harmless variation.
			- ? tell apart | approaches apart | difference between two | two approaches | two solutions | which approach | how do i choose | decide between | look identical | distinguish them | options apart | how would i tell | tell them apart | choose between
			- @ archimedes luther:96319f355f8fa0166438@d154e0513980581d32a6b3cc240363b46d7f1f59664ca57528e8eee41d9d6d7b
			- @ janus luther:8d5f0291cf8976c025b6@f2f2bcfec1966b0d1d6d7884dbb1d93ebe541f7ba88f26d301a5c30198453c17
			- @ lawful-variation luther:e875a4e9dfea95fbb86c@eadc54a91d0adaf4527652f60ea768cea6c676075510ae44b02c44e35d2c4f78
			- @ discriminate luther:6ce15b290687b5c57a0e@282fc40ac18eabc556ff0994297e8b89713a5877f2a8a75b456e94f018177464
	- Did the intended party benefit?
		- A completed task can leave the beneficiary no better off. Identify what they can now do or observe.
			- ? charged twice | actually helped | actually worked | actually received | user saw | user sees | customer got | made a difference | did it help | prove it worked | was it useful | real outcome | billed twice | whether it worked | did it work | actually get | did it make a difference | did it do anything | was it worth it | change actually helped | prove it to me | never got | nobody got | actually reach | never received | really work | got their | what good did | did it matter
			- @ recipient luther:34d72de046b22fb799e6@43c58c7248ec1a478af14306e19e2a5460847aad8af035e1aa9d3f03f874cda8
			- @ parallax luther:ebf8ac1a259240f28bf2@bb11ae4530d09b10d9d4a8f5c3638b33bb7a3b5a314e91906ad7a5a9bfc4dc53
			- @ rha-techno-evidence luther:c81af141844c0009c76d@aec544f98fd2903b4ab4538f9976a162038fdc374430638b8258ca9cb96e5476
			- @ delivery luther:424454b36103390fcb4e@8e9a33fa15529a8861d826f7f2341e934b3993eb266e8be72f1e6bb843e3af0a
	- Could every check pass while the result is wrong?
		- Compare the assertion with the promised result and try a bad construction that still passes.
			- ? tests pass | tests passed | tests are green | all green | false positive | passed but | passes but | changed the tests | test suite | passed yet | passes yet | green but | passing tests
			- @ frozen luther:0f721fc5e7ede49a5dea@d2cf2e3e532e9ff2413ec79c22b037c5be07842746c942381090f638d2c61bc1
			- @ battery luther:b6fa5eb2c445c8808740@4074dabe6f1ea27353e8fd164f5f02322e17df8097dfb2de1c1aa50ff41b1dc8
			- @ testgen luther:d03445d67efa4d7da7d6@affb2c72463ace5b1c384acc94853eb7a466fcf91209b6a5d63e8d142378f08e
			- @ corruption luther:5e7f6d5a11b1ea386071@13cf668f1371f7035d40f2902377f20cb4a4f6d12fe3b8e23c98ae6a6af38479
			- @ counterexample luther:00dd9323102df47ac400@c226fff99a477e89caf41053c2c8762170975ab969c0829de2ca6352083d588a
	- How do I measure correspondence?
		- State the expected and forbidden effects before comparing the independent observation.
			- ? calibrate parallax | use parallax | prediction + observation
			- @ parallax luther:ebf8ac1a259240f28bf2@bb11ae4530d09b10d9d4a8f5c3638b33bb7a3b5a314e91906ad7a5a9bfc4dc53
			- @ recipient luther:34d72de046b22fb799e6@43c58c7248ec1a478af14306e19e2a5460847aad8af035e1aa9d3f03f874cda8
			- @ counterexample luther:00dd9323102df47ac400@c226fff99a477e89caf41053c2c8762170975ab969c0829de2ca6352083d588a
- Diagnosis
	- Did the right result reach the right caller?
		- Distinguish sending, arrival and use. Trace one identifier through the handoff.
			- ? handed off | handoff | who received | who got | never arrived | lost the message | wrong caller | did it arrive | was it delivered | handshake | wrong destination | went to the wrong | sent but | wrong person
			- @ receipt luther:e70b876226c24a71e85f@0b376df24fde0fd24ee3159eda7f7dbe1f294e6a28abc06ec53b9513b8fc3a71
			- @ recipient-entity luther:0e62e75acbb16241ba2e@b3a6e40dd22ac72b296bb078324eb8b47a6035fe9ea969bf389fa69985239efc
			- @ join luther:aa94f0528e75c09a2cdf@a5c735d3da7ab4a4d22c4a678c4d6465a5600a66f43ab51b521da1cb16c64fd2
			- @ horus luther:cdeb7680cd849490e225@34e732f92a0ecf0bd52a1b1ffaae8d1b645344524861573fa64b04d0287e6861
			- @ recipient luther:34d72de046b22fb799e6@43c58c7248ec1a478af14306e19e2a5460847aad8af035e1aa9d3f03f874cda8
			- @ transfer-register luther:6b1d387651f3f32693c7@09f7e23574fc7894925e047fb160190c2a1a8ef1094cf6fd0842ba19e2e8f1fe
	- When did a working behavior disappear?
		- Compare the last known working revision and the first failing one under the same observation.
			- ? which change | what changed | who changed | introduced the bug | broke this | last working | change history | previous version | which version | used to work | worked yesterday | stopped working
			- @ supergit luther:e9f163bbdcd152c986a1@6750eb06463397dc202e551a75ed8b498d0c4b942432d7833423001b85030cd1
			- @ receipt luther:e70b876226c24a71e85f@0b376df24fde0fd24ee3159eda7f7dbe1f294e6a28abc06ec53b9513b8fc3a71
			- @ telemetry luther:c629abe025d70c7f4e2b@833410e3f47f9e6603d44d73e3277a36f5091b440b17e79c87b7edd1e8a6fa4f
			- @ rollback luther:a2e2bcd80ef2b43ed199@6ccc2953ddfb2cfdcb0d244010428e86ceabaaa39908112ff8a73107b76c8dd1
			- @ epoch luther:2d58909ee48f8a251400@90bd06edbff1478f6a4b2015cc327342f4c60529dc062ccc9265222b51cf983a
	- Why does a repair keep coming back?
		- Check whether the previous correction ever worked, whether it survived and whether the symptom has another cause.
			- ? keeps retrying | same broken fix | same failure | same mistake | stuck in a loop | keeps failing | try again | undo the change | roll back | fix itself | repair my code | keeps repeating | keeps trying | keeps breaking | again and again | same error | keeps coming back | over and over
			- @ healing luther:ca046d285597fa83fbb6@7205819feb874f0d1187c339720f84c88ebe829a6892ad5e528dcce9610bb40d
			- @ ariadne luther:c6fde3950f4b7c0af212@b1f03b458a7e4d601f951458ccdee02ea91f7daae7ef75a6e52e0424eb58bca8
			- @ automated-recovery luther:cdb3f1dd28ced645254f@59a5317fe9e4e98e0270b9bb78cec22ceee432ecd0bae635abb15263e3af1d04
			- @ rollback luther:a2e2bcd80ef2b43ed199@6ccc2953ddfb2cfdcb0d244010428e86ceabaaa39908112ff8a73107b76c8dd1
			- @ recovery-test luther:a14c6c2bef8dbd40bcdb@c6c507a3794f099bb7170268b30c79c1274c73418d3e0eace7655a94d0bac620
- Continuation
	- Who can authorize the next step?
		- Check the caller, current evidence and authority before suggesting a continuation.
			- ? who decides | allowed to proceed | can it continue | should we stop | resume the run | stop retrying | what runs next | who is in charge | who can approve | resume where | can we proceed
			- @ ada luther:1be906cf2063de603952@3fbfc9bfc51135e029813a55cf2f870f9977e32e53552718f5099c20284187f0
			- @ governor luther:be92a6e2e364a6848a88@fbf7da6b291756d177a8da5e7cc1a54c00a09861df8ec32f96b2e4afac915f7b
			- @ rha-techno-continuation luther:492b4da06d41d2e94bdf@b5d715418bb8551dbda12a91724185f3079cd2c5d08dc0b5f1da6923e6e57e2f
			- @ control-theory luther:fe544de2cf997e5f17b5@1b5e65a35e1e1dd15e45bb6da6e9fb071865450b9c77c4a70f80f3449b8d1177
			- @ continuation luther:059f2c6477ca48798e43@e89610f0c2a16ea7f5f0fb7ecbbea39a083f63d46f58d20d30905abcc2dcad75
	- Has the whole undertaking succeeded?
		- Check the original promise and the joins that separate local success from completion.
			- ? are we done | done yet | finished yet | how far away | what is left | what remains | good enough | met the goal | getting closer | how close are we | is it finished | anything left | ready to ship
			- @ convergence luther:ed2b1ed459b9a72b13c1@323c1c0ca75bc55a6a502d81590449aba30b9cd094cdc9e0b265dbaa138d9978
			- @ horizon luther:ad0d7f7e0b1ae70a7ee4@29c5770b31c16b8ecd66b6028916c5a13e0e347cbb5017019ad1ff7567203f77
			- @ root luther:3a24dc3a8c01b7daf5e6@05166c9892acd44f7269161c46a68f111a8eb90ad15c0aa69afa630382d2378c
			- @ coherence luther:ce7418581d14ba2f9fdf@372ca6cecafaaa92f9f2f6333c454a0b4b1ce50d5eef8b29949706c509ca0343
			- @ superlativity luther:7eb24222e520bd7a8e01@fa91f53c10f3b00ca38b61038a69464550d02e7af808a44847c3fd33f3605f9d
			- @ gate6 luther:36d0efdc4e553d85ed12@e481cb3cb0ef48347ac92e376280fd3045b2e0b907556dae7d71ad25957ab677
- Resources
	- How much intelligence does this task require?
		- Compare sufficient capability on the same obligation before paying for extra inference.
			- ? smaller model | local model | cheaper model | bigger model | which model | less compute | run locally | weaker model | less powerful model | smaller ai | which llm
			- ! bicycle | car model | model train | camera | bike | vehicle
			- @ rha-techno-capability luther:ef36fea59e8cf71901a4@bdca1dd52d2f7fc910328337b2d83f7fc634cd87d76c5c4783a56ba28ba00798
			- @ rha-techno-competition luther:76749d515f261ed1942e@18ea483aa260f2ea34a5494314aa8ea6f7066451cb432700dd8f6d3657483f1c
			- @ paired luther:4dcf4d4e74c3f6c69b64@a9663f0e8c0f3c47e53b318e68cef7f30a523f4b306f6066a0da3e51ddf9bb98
	- Is Loom actually running inference on this computer?
		- Look for evidence of a request reaching the local provider. A selected connection alone cannot prove use.
			- ? inference locally | local inference | loom + local model | loom + locally | loom + local ai | loom + local provider
			- @ loom-local luther:7312909f8789f9254d3a@cf3022312684c2cb15c772fdb2b28ccb3d8a02c7cd6e0c9e765c2b167c7244f1
			- @ loom luther:af0267a2ce80e6f59377@b1243cd857c7a26312e43cc1ddcdf510cbfd1b9d8222c172484191e6f580daf0
	- How do I install Loom on a Mac?
		- Distinguish the desktop application from the skill and check platform-specific prerequisites.
			- ? loom + mac | loom + macbook | loom + macos
			- @ loom-mac luther:6ee9b09fef2643d7a460@12b68127720f0c8c1ed7ee3f84313e83d0bf265d102f5f57db51c1bfaa90ea2c
			- @ loom luther:af0267a2ce80e6f59377@b1243cd857c7a26312e43cc1ddcdf510cbfd1b9d8222c172484191e6f580daf0
- Orientation
	- How do the parts of RHA fit together?
		- Explain the family, its procedures and their exchanges through the reader’s example.
			- ? what is rha | how does rha work | what are patrons | rha + overview
			- @ rha luther:39602d818b9949c2d05a@81c08b88f94d1a2c80ba2e8e39736cf463873c711166bd7b2943ef0505f569a8
			- @ patron luther:bdd389af190c012e9492@e3393abcc80ea4428c22764cfcfa0af8c9d936a9a03426b562f52dd586c10476
			- @ rra luther:9c48ba9e0ad521661009@ca1b8d66e56c734eaf8454d61a01243f073e7e66785f6bae6805f82495e5a008
			- @ rhsa luther:8eaffe0a9a8b178c607a@25c9eca8c0bf68369f4f74a4d5aa062e262cf424b1918482001614a806751e76
			- @ rha-techno-charter luther:33e1ac2368c3dd035607@ab51867158cff01bc5c14f1ca3b0015c23bfa318c1368eaf41bbd54ea56e0cb6
			- @ rha-techno-exchange luther:ede704d0225666b1201a@e9110a417ccd8e111b0e36c5f7ecc5c73392fcf8f0686eee0243aeb85fe5cfa8
			- @ rha-techno-example luther:9a645c0f69ea68813a79@4475550ba23eac848777e08936c6fd42a1bbed7719997f1f63b5fd1c55256f3e
	- Has an explanation preserved what the reader needs?
		- Ask which decision the reader can make after receiving the information.
			- ? what did they understand | did they learn | lost in translation | how do i explain this
			- @ rha-techno-fidelity luther:050a6dfbd7cb7ee48464@3894ef762526a068d56a6c6b3e1e8cb7cc470a57ddfd681852b77b8f15ec6bb5
			- @ rha-techno-reader luther:1ce4079d83c7ee26af38@cba34767bd4ec02fc397008beb28107d4ecbb7ce90033e8b57b14cd30c989940
			- @ recipient luther:34d72de046b22fb799e6@43c58c7248ec1a478af14306e19e2a5460847aad8af035e1aa9d3f03f874cda8
	- How does a Quipu reference work?
		- Distinguish a stable identity, a particular revision and each place it occurs.
			- ? how do hashkeys work | quipu + pointer | same record | multiple occurrences
			- @ quipu luther:3ddec6bc86af3507d3ca@7c6e60095dfa44a69f9ea4d3af1b334ed381f2aa9613adb9fcf3103e33b06220
			- @ occurrence luther:a9aba74d96b412989f17@36b6aa89b5530a4d8852c73d74768ddd9729a972de4b6b168a01a19992b54710
- Evidence fields
	- Test admission
		- Which checks can be admitted before a feature exists?
			- Keep the textual screen, correction allowance and release boundary together.
				- ? born red | born green | weak test | empty implementation | before construction + test | before construction + tests | born + writer | checker + writer | check + sent back | test + unresolved | horus born | before anything is built
				- @ port-horus-born luther:0995c5ac9856a06bcf30@15113a8098a41512e48ce8e7b7c966e4b9daa5215db83efa00b4c077e0eae0d3
				- = port-horus-born procedure=execution,retry,blocking,procedure
				- @ born luther:ebd220e7d812ecd82bc5@4e8456dcf2c11ee00460d3402acb36be88efe4725049a284f4ef77a9e2f2b931
				- = born procedure=execution,retry
	- Continuation
		- How is a blocked assignment parked?
			- Retain the saved caller, the reopening conditions and the independence of other work.
				- ? defer | deferral | branch + approval | parking + branch | blocked + saved | stuck + approval | independent work + save
				- @ port-horus-defer luther:9d08f74ccba5631e7856@62fb45981f94044e660eb349a23c4ee8d2152e647bc8a07dd473db21310050f0
				- = port-horus-defer definition=identity
				- = port-horus-defer procedure=procedure,retry,blocking
	- Delivery
		- May we deliver this snapshot again?
			- Recheck attempt authority and the separate downstream obligation.
				- ? false battery | send + again | resend | unchanged + send | another attempt + delivery | release + pass | send + failed
				- @ op-false-battery luther:26162896f537b91dbe32@1fcb14fede151479aeb291313acf6864fef347645d73f0e0e3e3730f9f5f870c
				- = op-false-battery definition=identity
				- = op-false-battery procedure=procedure,authority,blocking
	- Dispatch
		- Which sequence governed a specific job?
			- Distinguish prescribed order from recorded execution.
				- ? order + guide | first + guide | which step + first | test first + code first | code first | observed order | instruction order
				- @ order-conflict luther:c4711a308dafe24b8f8f@bf925173f5257c9b3ea9b1ec4de1eb9e647e528d6e4ea95bbd8cc187d9ceb3a7
				- = order-conflict definition=authority
				- = order-conflict procedure=procedure,observed
	- Experiment
		- What does a parking fee repair establish?
			- Keep the rate, boundary and misleading alternative together.
				- ? car park | parking fee | parking repair | cars + price | stay + bill | parking + cap
				- @ parking luther:da8b1d0f695b3c21e2b7@e7fbfa18bedf55fbafa311746336e6be54a822bd8efec6ad222932b9feecdcfa
				- = parking definition=scope
				- = parking procedure=procedure
				- = parking example=example
	- Experiment
		- What did the mechanical generation run measure?
			- Separate the generated checks from the processes and the cost boundary.
				- ? linux + trial | linux + build | mechanical generation | subprocesses | generated tests + scopes | linux + checks
				- @ assay luther:6db8f47d165760895075@0a6351614e0cc4a2036c5acb288d1ab4cf3af3a16c5025b6b6d373a7aea5bca3
				- = assay definition=scope
				- = assay procedure=procedure
				- = assay example=example,limits
	- Experiment
		- Did importing a document establish eligibility?
			- Compare recognized structure with actual executable eligibility.
				- ? intake | old document | document + headings | diagnostic copy | cards + gaps | document + build
				- @ intake luther:4684d13d5b82c4fd6670@9761d2665428d18d1c074f8594e4d32e5682afefad8d95b6cc7f75ca2fec2bdb
				- = intake definition=scope
				- = intake procedure=procedure
				- = intake example=example,limits
	- Experiment
		- Do simultaneous faults interact?
			- Preserve the reference observation and the direction of each discrepancy.
				- ? paired corruption | simultaneous faults | two bugs | two defects | masked failures | mask + failures | gained failures
				- @ paired luther:4dcf4d4e74c3f6c69b64@a9663f0e8c0f3c47e53b318e68cef7f30a523f4b306f6066a0da3e51ddf9bb98
				- = paired definition=scope
				- = paired procedure=procedure
				- = paired example=example
	- Experiment
		- What survives reducing a shipment history?
			- Distinguish the input population, the pair relation and its repeated occurrences.
				- ? shipment + histories | shipping + rows | dispatch board | shipments + display | shipment + history
				- @ dispatch-board luther:4e50400561b0ef7708b5@7a2ae91c6917509c112edc97d81b8b6024406e319e9a11dfe090609a21c202b6
				- = dispatch-board definition=scope
				- = dispatch-board procedure=procedure
				- = dispatch-board example=example
	- Experiment
		- What supports a claim about changing a model prompt?
			- Keep measurement provenance and causal limits attached to the result.
				- ? gemma + experiment | small model + statements | small model + exercise | multipropositional | model + several | gemma + improvement
				- @ gemma-study luther:5b7fe7604ac376a39be8@da7b0be42043a00f4e00638d281869269f93e113ddce437654841fddbad0ef9e
				- = gemma-study definition=scope
				- = gemma-study example=example,limits
				- = gemma-study procedure=replication
	- Concept
		- Does a recurring property have value?
			- Separate recurrence from contribution.
				- ? harmonic | superlative echoance | rejected designs | recurring property | recurring + mistake
				- @ harmonic luther:97e51d9adf02cb994839@de7fd870f092922b69865d2dd931e11ec612edd6f207801405d6f8f170a857fc
				- = harmonic definition=identity
				- = harmonic procedure=procedure
	- Concept
		- Who deserves credit for an existing result?
			- Separate successful fulfillment from its cause.
				- ? exoconvergence | already working + credit | worker + credit | file + credit | credit + earlier
				- @ exo luther:f9d1d84faa966c770f19@e93e4345782728b006dfbd789f759b1ee4103fec38892a94cb073faaf5076383
				- = exo definition=identity
				- = exo procedure=procedure
	- Experiment
		- What did the print-shop crossing actually test?
			- Retain the unit mismatch, neighboring control and scope of the probe.
				- ? physical sheet | print shop | pages + billing | cents + sheet
				- @ wiring luther:68f947a512f5a3a8e96e@916c3f55232f7a90d7ddcf440e8daed05489c9933416d6f84ff6c7cbc9cd6bbc
				- = wiring definition=scope
				- = wiring procedure=procedure
				- = wiring example=example
	- Dispatch
		- Who establishes the cause and who can authorize correction?
			- Distinguish a ruling from the authority to perform a repair.
				- ? ariadne + repair | responsible epoch | ariadne audit
				- @ port-ariadne-audit luther:bb62e08fa89656b154b8@991dbcf8e6dacc0e6e75ac6b37fcc804120c0e98e8a83b67677629d39c2f39f4
				- = port-ariadne-audit definition=identity
				- = port-ariadne-audit procedure=procedure,authority
	- Dispatch
		- What must be invalidated after a changed premise?
			- Check both dependency sets and preserve healthy independent work.
				- ? reopen + dependencies | changed premise | horus reopen
				- @ port-horus-reopen luther:192280b6d18707476ac4@33ce96240e8504719f5644058a00e0a0d199cf554326451f6dcd66e8f9b073a6
				- = port-horus-reopen definition=identity
				- = port-horus-reopen procedure=procedure
<!-- /situations -->
```


## RHA family

- `luther:39602d818b9949c2d05a@81c08b88f94d1a2c80ba2e8e39736cf463873c711166bd7b2943ef0505f569a8` [RHA](foundations/family/rha.json) (`rha`) — Recursive Healing Algorithm. A family of procedures that independently check results and return unmet obligations for correction.
- `luther:9c48ba9e0ad521661009@ca1b8d66e56c734eaf8454d61a01243f073e7e66785f6bae6805f82495e5a008` [RRA](foundations/family/rra.json) (`rra`) — Recursive Research Algorithm. A research procedure that turns unresolved findings into further questions and checks the resulting evidence.
- `luther:8eaffe0a9a8b178c607a@25c9eca8c0bf68369f4f74a4d5aa062e262cf424b1918482001614a806751e76` [RHSA](foundations/family/rhsa.json) (`rhsa`) — Recursive Healing Source Algorithm. Applies RHA to finding sources, checking evidence and resolving discrepancies.
- `luther:1fc2aa73c7b4514379a6@611404d7bd980956a52bdf212e97f9f920edcbbc9df930272c22c0b0bd315585` [Constellation](constellation/operation/constellation.json) (`constellation`) — The RHA software construction package. A host agent uses its Patrons to specify, build, test and deliver software.
- `luther:e81bbae572e7c2d27964@c8a3dbea44346bc9ed94080852abba9f63c2d7303882663702cdd164e20425b3` [Workshop](constellation/operation/workshop.json) (`workshop`) — Development mode in which the user and agent explore alternatives and settle requirements.
- `luther:33f00a99400d73efcf59@b1da84944c641289f8e602e3eb62ebe5f6f4c783cfca62cb6ed7f8f88d0794f4` [One-shot factory](constellation/operation/factory.json) (`factory`) — Development mode in which a single commission initiates construction and verification against an approved specification.
- `luther:57c57b29eb5f60f37d7e@d5170d243c98a0e97f08eccf5b818988875dbcaa4b18ef75d5a97cfc30566b88` [RHSA · Search](foundations/family/search.json) (`search`)
- `luther:4a8176888fdb9b74e816@5f6142606e00c74c78d1c383df3c77eda4a409a6474f2d08cce7ad8b866fce31` [CRA](foundations/family/cra.json) (`cra`)
- `luther:af0267a2ce80e6f59377@83534f79a98afbc095912b59a71c0c43b96666bf9609be14e5ab4aa604293c78` [Jacquard’s Loom](constellation/operation/loom.json) (`loom`)

## Principles

- `luther:7eb24222e520bd7a8e01@fa91f53c10f3b00ca38b61038a69464550d02e7af808a44847c3fd33f3605f9d` [Superlativity](foundations/principles/superlativity.json) (`superlativity`) — Directional correctness of a reasonable candidate relative to the current position.
- `luther:ce7418581d14ba2f9fdf@372ca6cecafaaa92f9f2f6333c454a0b4b1ce50d5eef8b29949706c509ca0343` [Coherence](foundations/principles/coherence.json) (`coherence`) — Determination of whether a candidate and all protected obligations can hold together.
- `luther:ed2b1ed459b9a72b13c1@323c1c0ca75bc55a6a502d81590449aba30b9cd094cdc9e0b265dbaa138d9978` [Convergence](foundations/principles/convergence.json) (`convergence`) — Verification that the required effect reached the intended recipient under the agreed conditions.
- `luther:ad0d7f7e0b1ae70a7ee4@29c5770b31c16b8ecd66b6028916c5a13e0e347cbb5017019ad1ff7567203f77` [Convergence horizon](foundations/principles/horizon.json) (`horizon`) — An intermediate state whose attainment makes the next required operation possible.
- `luther:a8f11f765db443a96385@f8534935dac206a78516a9c62d9973daab3fba10d5ae672f7b58448d990be8b6` [Five invariants](foundations/principles/principles.json) (`principles`)
- `luther:776a63b9882fd7ac117e@803bc7142e955ff63901f420e7ebaa8b32fac7d57fcc24a86f182d45f54a193a` [Decomposition](foundations/principles/decompose.json) (`decompose`)
- `luther:7bb3daffbece6faf7bbb@5c05f8ae2bd887b526582c617bbc92e328cc8da8f6061004368c534e37cb6f29` [Recursion](foundations/principles/recursion.json) (`recursion`)
- `luther:f33131875db8a8963689@54f8048a428cf18a8d86ceb8ad068aca116af4f8907bf1387e248016e48e9e18` [Demarcation](foundations/principles/boundary.json) (`boundary`)
- `luther:80b28fa4168202f85408@e3bdd79cd5c36ee6bea1dc154f8cddd9a1213876b4937add36df183f6f101ded` [Demerit](foundations/principles/demerit.json) (`demerit`)
- `luther:b4577f4768cfae1ba20b@486f622efea29f62cb58fb37aabc4ec25c29c622489fd8fcdd745f484053dc07` [Corruptibility](foundations/principles/corruptibility.json) (`corruptibility`)
- `luther:97e51d9adf02cb994839@de7fd870f092922b69865d2dd931e11ec612edd6f207801405d6f8f170a857fc` [Harmonic](foundations/principles/harmonic.json) (`harmonic`)
- `luther:f9d1d84faa966c770f19@e93e4345782728b006dfbd789f759b1ee4103fec38892a94cb073faaf5076383` [Exoconvergence](foundations/principles/exo.json) (`exo`)
- `luther:c2598d2fb9416a1cfa03@1415ce40b8bee2fbbb7706db006ff584cf93c8cd78ac1eefad2d7fbc971b7ca2` [False Flag](patrons/janus/false-flag.json) (`false-flag`)

## Patrons

- `luther:bdd389af190c012e9492@e3393abcc80ea4428c22764cfcfa0af8c9d936a9a03426b562f52dd586c10476` [Patron](patrons/patron.json) (`patron`) — A named procedure that combines operations a user would otherwise prompt an AI assistant to perform individually.
- `luther:737829f35054a6255a99@ae515498567f2185cacbd645cdee80c2807ca19d511e681cd48e3fd4c54449a2` [Triple Hecate (Hecate)](patrons/hecate/hecate.json) (`hecate`) — Decomposes a subject, enumerates consequential possibilities and reduces them according to necessity and sufficiency.
- `luther:15b9d4cd024a3aa6df1f@4eb18fe22e636b1ac9afbb85e9ba339132f792f7d43cd1edf32ac22750f55d9d` [Trismegistus (Megistus)](patrons/megistus/megistus.json) (`megistus`) — Translates a promise into executable duties and checks whether the resulting evidence establishes the original promise.
- `luther:cd87aa4b2bb6f5565583@be8dd9e78337c50bd516268d057023349f99d040ff75cff14b274160da07854d` [Jacquard](patrons/jacquard/jacquard.json) (`jacquard`) — Organizes requirements into executable rows, dependencies and acceptance criteria.
- `luther:1be906cf2063de603952@3fbfc9bfc51135e029813a55cf2f870f9977e32e53552718f5099c20284187f0` [Ada Lovelace (Ada)](patrons/ada/ada.json) (`ada`) — Binds evidence to the current job, orders dependencies and selects the next permitted operation.
- `luther:cdeb7680cd849490e225@34e732f92a0ecf0bd52a1b1ffaae8d1b645344524861573fa64b04d0287e6861` [Horus](patrons/horus/horus.json) (`horus`) — Supervises execution, coordinates workers, records handoffs and controls delivery.
- `luther:8d5f0291cf8976c025b6@f2f2bcfec1966b0d1d6d7884dbb1d93ebe541f7ba88f26d301a5c30198453c17` [Janus](patrons/janus/janus.json) (`janus`) — Constructs and compares alternative states to isolate consequential differences or produce counterexamples.
- `luther:c6fde3950f4b7c0af212@b1f03b458a7e4d601f951458ccdee02ea91f7daae7ef75a6e52e0424eb58bca8` [Ariadne](patrons/ariadne/ariadne.json) (`ariadne`) — Traces a failure through recorded evidence to identify the responsible operation and repair owner.
- `luther:c057cb781df32d151b51@18cce6e5b31df198deac31d72a37ee43b258c796e6e0acefdc5b933b4cc609f3` [Daedalus](patrons/daedalus/daedalus.json) (`daedalus`) — Works backward from an obstructed outcome to construct a missing contract, observation or capability.
- `luther:96319f355f8fa0166438@d154e0513980581d32a6b3cc240363b46d7f1f59664ca57528e8eee41d9d6d7b` [Archimedes](patrons/archimedes/archimedes.json) (`archimedes`) — The component that inventories test obligations and their corresponding observations.

## Patron operations

- `luther:32ccfcefbf0538613cd0@822f8917563aae42f465a231204bb380e0c0a73d32c46cd6b28ba28e903fc17b` [Enumeration](patrons/hecate/enumerate.json) (`enumerate`) — Identification of the cases, alternatives or obligations relevant to a subject.
- `luther:b54d61a6820dbc5d311e@c7e36241eced8d578d6369e4baddf2af123cb04c6936492b3826f47ba674ff95` [Reduction](patrons/hecate/reduction.json) (`reduction`) — Elimination of candidates that fail the applicable criteria or contribute no necessary distinction.
- `luther:ebf8ac1a259240f28bf2@bb11ae4530d09b10d9d4a8f5c3638b33bb7a3b5a314e91906ad7a5a9bfc4dc53` [Parallax](patrons/ada/parallax.json) (`parallax`) — A comparison of the required and retained obligations that exposes omissions or mismatches before acceptance.
- `luther:a5eb9ffcfb8a7d976611@43ab18e897a4c8d232282e3f94c9a90244d4ed978934b39e66a8c55f1d66949e` [Negative construction](patrons/daedalus/negative.json) (`negative`) — Derivation of an architectural change from evidence that the current arrangement cannot fulfill an obligation.
- `luther:0cfc64677fcd9a5f918e@d1844b4cf81dac72a3146448c0fc9d3a78f60ecb2f5f20ae0b4d05d109c91614` [Lowering](patrons/megistus/lower.json) (`lower`) — Translation of a higher-level requirement into concrete executable duties.
- `luther:e4bed4bfe6600f302493@aabb9ff04c02e5a2d6f1e089061e2daf7dfbe3d15ebc33622902262b08e807cb` [Expansion](patrons/hecate/expansion.json) (`expansion`)
- `luther:413135cc96c3a3137bb9@7b77c7b0f78863e39770f4d8911d6f7b223b714eb0d926eed55304db7efd48c5` [Tier 3 admission](patrons/hecate/admission.json) (`admission`)
- `luther:72bea4a069387edca3cf@a4833f0a4af89e55331e24a386cb98e7b88954b7b3c11db9dfc3c60a6c9dac91` [Interpolate](patrons/ada/interpolate.json) (`interpolate`)
- `luther:51233fe5c01dd727ceb4@07d68568d524429133db9dd3bbbdc63ff98d195b0d76802f0697ca52b3d1b4ee` [Obviate](patrons/ada/obviate.json) (`obviate`)
- `luther:7c5c0a3f846ed4335d09@c0ce5a6d06539d91ab43a4512c724e6f138d5f0d8f5c31d9d97ba65b38d161d6` [Positive Janus](patrons/janus/positive-janus.json) (`positive-janus`)
- `luther:7911a9e176d7f1666af7@82dd132c630ddca63ac99df671d19f7b946f5822885473f3412f6286cef50993` [Negative Janus](patrons/janus/negative-janus.json) (`negative-janus`)
- `luther:da0cff36743e76fb9fa8@1b9941db8ceb2539346f047008dc6afa6cc96d595d0342070de3fa4ef39464ab` [Regress](patrons/daedalus/regress.json) (`regress`)
- `luther:bbfdb0929d24804538dc@14afa791121c8d0e2129e683005b336245b4f34bf757fc3cd2dec5e8f407793b` [Challenge the join](patrons/daedalus/challenge.json) (`challenge`)
- `luther:371360a624b11187e973@33836fc4ac80b1c2139a1ab67c8e90dddf51d27b6de52d940cc31904cc35a0bc` [Trace](patrons/ariadne/trace.json) (`trace`)
- `luther:60c3b8e2c3e5f68a877f@8eb45c85152074e478ab59e2e9f3cb9bdac86964f5a703f931d882ba8727f194` [Upward examination](patrons/megistus/upward.json) (`upward`)
- `luther:e165111ffcb19607a06a@91ce1f6e3fb36b33ce9ec35a52ee380be33d74db9028d566034b06c4a5e0bcda` [Swarm dispatch](patrons/horus/dispatch.json) (`dispatch`)
- `luther:ebd220e7d812ecd82bc5@4e8456dcf2c11ee00460d3402acb36be88efe4725049a284f4ef77a9e2f2b931` [Born red / born green](patrons/horus/born.json) (`born`)
- `luther:086c279915f0513a1019@bad0d13520808d6bc2d15fcb9b698ccbf0834591e4b3194f2a4dcaf7b31a8b79` [Narrator](patrons/horus/narrator.json) (`narrator`)

## Generation and recovery

- `luther:fcb786be3dc5a36bbcf6@868548ea818bfe514c85cb7c32e9e9be405a2eef207811c64649bde506ada2bb` [Mechanical composition](construction/generation/mechanical-composition.json) (`mechanical-composition`) — Construction from settled rules and existing relationships through deterministic transformations.
- `luther:d43fb3d27b27e19d9e35@3dd7594e7cc916d8bf15734db44569e2d63cc37f5214fa2da5ae4a6ba23d0d67` [Rail](constellation/operation/rail.json) (`rail`) — An ordered set of operations connected by explicit inputs, outputs and acceptance conditions.
- `luther:2d91dd0f918ec60da595@c5cb812ab163097d95d24aca0d9ca483a3c7b9875eb023fb8263338a3ac67d1f` [SpecGen](construction/generation/specgen.json) (`specgen`) — Converts an intention into executable Jacquard rows, exposing decisions that remain unsettled.
- `luther:d03445d67efa4d7da7d6@affb2c72463ace5b1c384acc94853eb7a466fcf91209b6a5d63e8d142378f08e` [TestGen](construction/generation/testgen.json) (`testgen`) — Converts approved obligations into executable checks for individual features and their composition.
- `luther:6c6fa535489567d0f069@a6e93077a94692361bf187f9935fb34b49ada7fd86a8dabf614f9d80815edcc7` [CodeGen](construction/generation/codegen.json) (`codegen`) — Generates implementation code from approved requirements for verification against the frozen tests.
- `luther:f0221973ca2b738b358f@c87454cff156fa1bd7dc51a1748f80a9f934c3b84c6314ab9d7ed5d2c9218c9f` [Legis](constellation/operation/legis.json) (`legis`) — The compiler and instruction set that determine execution order, dependencies and permitted transitions.
- `luther:ca046d285597fa83fbb6@7205819feb874f0d1187c339720f84c88ebe829a6892ad5e528dcce9610bb40d` [Self-healing](constellation/recovery/healing.json) (`healing`) — A bounded cycle of fault diagnosis, targeted correction and requalification against preserved obligations.
- `luther:a2e2bcd80ef2b43ed199@6ccc2953ddfb2cfdcb0d244010428e86ceabaaa39908112ff8a73107b76c8dd1` [Rollback](constellation/recovery/rollback.json) (`rollback`) — Restoration of the prior state after a proposed change fails qualification.
- `luther:85bce5ae1266cb7f6bc0@d6e41d281ffad8098d6bd225aca3a98fe1b8096b7a6b01d5f3b3d3acb457f86d` [MechanicalGen](construction/generation/mechanicalgen.json) (`mechanicalgen`)
- `luther:1f2f54bd7ee0b9fd7c54@af72a853df8fb4d66d5e7d7f2ba36f743eb76a7135ba25571bb48a46cebf3165` [Fit](patrons/archimedes/fit.json) (`fit`)
- `luther:28dfd87caff4b409eb5b@8c8e33c53127ae407b623c2dfe691ba9487c47ac4973d091662373fcf312b721` [Oracle compiler](construction/generation/oracle.json) (`oracle`)
- `luther:fb989824cccb5667245e@c481f8c0cef502bf706d4877d03e5d7a31bdcd8b3a2fffeafc346ee222b5295f` [Flash Healing](constellation/recovery/flash.json) (`flash`)
- `luther:059f2c6477ca48798e43@e89610f0c2a16ea7f5f0fb7ecbbea39a083f63d46f58d20d30905abcc2dcad75` [Continuation](constellation/recovery/continuation.json) (`continuation`)

## Contracts and evidence

- `luther:6b72323226d0e1c8082d@6e59042ecc4f308602911ccd796bef022dfdf7336ec8aeedfc05b3e89ef6f1d4` [Jacquard row](construction/contracts/row.json) (`row`) — A numbered specification entry linking an obligation to an operation, its conditions and observable examples.
- `luther:2e94c2f3b3777afe98bb@ac9fedc285a6c469f0effe6588f37b872f3cb30a5e2c33cef9c8e74bd0c94e0e` [Obligation](construction/contracts/obligation.json) (`obligation`) — An identifiable requirement whose fulfillment can be checked.
- `luther:708913c22e16a75b335b@2ec001a7ba3329fbe80452a227b513bd6853f524cb1615beeb329e2265bf2241` [Contract](construction/contracts/contract.json) (`contract`) — An agreement defining what a producer supplies, what a recipient requires and which conditions must be preserved.
- `luther:aa94f0528e75c09a2cdf@a5c735d3da7ab4a4d22c4a678c4d6465a5600a66f43ab51b521da1cb16c64fd2` [Join](construction/contracts/join.json) (`join`) — The connection through which one operation supplies another.
- `luther:34d72de046b22fb799e6@43c58c7248ec1a478af14306e19e2a5460847aad8af035e1aa9d3f03f874cda8` [Recipient effect](construction/contracts/recipient.json) (`recipient`) — The observable change produced when the intended recipient uses a result.
- `luther:3a24dc3a8c01b7daf5e6@05166c9892acd44f7269161c46a68f111a8eb90ad15c0aa69afa630382d2378c` [ROOT](construction/contracts/root.json) (`root`) — The assembled application considered as a single subject of verification.
- `luther:2d58909ee48f8a251400@90bd06edbff1478f6a4b2015cc327342f4c60529dc062ccc9265222b51cf983a` [Epoch](construction/contracts/epoch.json) (`epoch`) — A unit of work that can be executed, checked and repaired separately.
- `luther:e70b876226c24a71e85f@0b376df24fde0fd24ee3159eda7f7dbe1f294e6a28abc06ec53b9513b8fc3a71` [Receipt](verification/evidence/receipt.json) (`receipt`) — A record of a particular handoff or operation, including its identity and reported outcome.
- `luther:e9f163bbdcd152c986a1@6750eb06463397dc202e551a75ed8b498d0c4b942432d7833423001b85030cd1` [Supergit](verification/evidence/supergit.json) (`supergit`) — The identity and revision system linking artifacts, operations and evidence.
- `luther:c629abe025d70c7f4e2b@833410e3f47f9e6603d44d73e3277a36f5091b440b17e79c87b7edd1e8a6fa4f` [Telemetry](verification/evidence/telemetry.json) (`telemetry`) — Recorded measurements of execution, including duration, token usage, operation counts, targets and outcomes.
- `luther:0f721fc5e7ede49a5dea@d2cf2e3e532e9ff2413ec79c22b037c5be07842746c942381090f638d2c61bc1` [Frozen tests](verification/evidence/frozen.json) (`frozen`) — Checks held unchanged during implementation and repair to preserve the acceptance standard.
- `luther:58fd30b69754bc8e21bf@184e700bd695de78fcaa10d991ded949f61f1849caba591df21cedd45b2f9f9b` [Witness](verification/evidence/evidence.json) (`evidence`)
- `luther:e081b04e8e666f9dadaf@4d4a7ae155a0323e908ce0b80cf4d7cd2148cf5c5d833fc57e04f51312b98164` [Jacquard rubric](patrons/jacquard/rubric-row.json) (`rubric-row`)
- `luther:52a18539bf0a974c7208@1a859f8b7f85285f4d8292a1274db806f8fae58b97feb667a222a85bf2c5ab53` [Ledgers](verification/evidence/ledger.json) (`ledger`)
- `luther:424454b36103390fcb4e@8e9a33fa15529a8861d826f7f2341e934b3993eb266e8be72f1e6bb843e3af0a` [Delivery](verification/evidence/delivery.json) (`delivery`)

## Verification

- `luther:00dd9323102df47ac400@c226fff99a477e89caf41053c2c8762170975ab969c0829de2ca6352083d588a` [Counterexample](verification/controls/counterexample.json) (`counterexample`) — A case that satisfies the stated premises while violating the claimed conclusion.
- `luther:b6fa5eb2c445c8808740@4074dabe6f1ea27353e8fd164f5f02322e17df8097dfb2de1c1aa50ff41b1dc8` [Recursive Test Battery](verification/controls/battery.json) (`battery`) — A suite that subjects software, its checks and their supporting evidence to controlled variations and faults.
- `luther:e313ee22c8aafc86d418@629ecd0e01fa42ae86d8ae53a24e9a2eba05815bc4848da895dc1184970df048` [Six judgments](verification/judgments/gates.json) (`gates`)
- `luther:059d007a07706aaa8114@d14b9305a68afe854e9cdae1fbcf143be0b0e39c67cd33fd9a11dcd568140fb4` [G1 · Necessity](verification/judgments/gate1.json) (`gate1`)
- `luther:2b53578161c007fbcf42@ad2b74eb62599d8cf6a99fd198b73cb94c3406aeafc4aadc48e41778344f4782` [G2 · Sufficiency](verification/judgments/gate2.json) (`gate2`)
- `luther:6ce15b290687b5c57a0e@282fc40ac18eabc556ff0994297e8b89713a5877f2a8a75b456e94f018177464` [G3 · Discrimination](verification/judgments/discriminate.json) (`discriminate`)
- `luther:276545d7ec0a0ea4a9ed@94285c92449060d3a7a2a7541a4f8203039327505da58f317a59fbb1e6de27a9` [G4 · Composition](verification/judgments/gate4.json) (`gate4`)
- `luther:2aa3d2f1e04fc08ed35a@28f78f45977cbd03e9faa6c2ca20a41cf9ab9b4f28d3bcdf3240ab25c43d838d` [G5 · Reconstruction](verification/judgments/reconstruction.json) (`reconstruction`)
- `luther:36d0efdc4e553d85ed12@e481cb3cb0ef48347ac92e376280fd3045b2e0b907556dae7d71ad25957ab677` [G6 · Closure](verification/judgments/gate6.json) (`gate6`)
- `luther:dc0cf937567764a9e0fb@f02b7cb9f76197933b7ee3b51b6ab9de27e8346c6e3505062e3d0b195e06eacc` [Positive, adverse and invariant twins](verification/controls/controls.json) (`controls`)
- `luther:b5e004870a5d8deb8279@77d8c44f7f27681b461962facc7d2c6edb21c0f3ae4e92a3c4f12648326103d4` [Consequential collision](verification/controls/collision.json) (`collision`)
- `luther:6dd1b225efb16b079b99@61bdf506e43361eaa7d4a86d711f54d286b134ed035f99327affeccea8af6938` [Minimum suite](patrons/archimedes/minimum-suite.json) (`minimum-suite`)
- `luther:9a027b2df34e8f05c793@3a8c7f278bdf2bfef474741e995504509d5877cc5df8968d183bc727c3e68cd4` [Open work](verification/controls/open.json) (`open`)
- `luther:ef398aecbf33a7323160@c08de8250696103101d0c612e40555dad0184cc3024e5c105b57aebbb9fdf7c4` [Tombstone](constellation/recovery/tombstone.json) (`tombstone`)

## Experiments

- `luther:6db8f47d165760895075@0a6351614e0cc4a2036c5acb288d1ab4cf3af3a16c5025b6b6d373a7aea5bca3` [Mechanical generation trial](verification/experiments/assay.json) (`assay`)
- `luther:68f947a512f5a3a8e96e@916c3f55232f7a90d7ddcf440e8daed05489c9933416d6f84ff6c7cbc9cd6bbc` [Duplex Desk](verification/experiments/wiring.json) (`wiring`)
- `luther:4e50400561b0ef7708b5@7a2ae91c6917509c112edc97d81b8b6024406e319e9a11dfe090609a21c202b6` [Dispatch Board](verification/experiments/dispatch-board.json) (`dispatch-board`)
- `luther:4dcf4d4e74c3f6c69b64@a9663f0e8c0f3c47e53b318e68cef7f30a523f4b306f6066a0da3e51ddf9bb98` [Paired corruption](verification/experiments/paired.json) (`paired`)
- `luther:da8b1d0f695b3c21e2b7@e7fbfa18bedf55fbafa311746336e6be54a822bd8efec6ad222932b9feecdcfa` [Parking repair](verification/experiments/parking.json) (`parking`)
- `luther:4684d13d5b82c4fd6670@9761d2665428d18d1c074f8594e4d32e5682afefad8d95b6cc7f75ca2fec2bdb` [Loom snapshot intake](verification/experiments/intake.json) (`intake`)

## Research register

- `luther:3ddec6bc86af3507d3ca@7c6e60095dfa44a69f9ea4d3af1b334ed381f2aa9613adb9fcf3103e33b06220` [Quipu](luther/quipu/quipu.json) (`quipu`)
- `luther:efd137e1d395dc182671@445e6f6a3cecaf8772e45f181bdc194a8941a1035bfb11491c6510ff67b5f1d1` [Loom Notation](research/representation/notation.json) (`notation`)
- `luther:4791c52859c8e3439a4f@7b05e2e1b5681f3c0ef948aa150f8cdb7e936fd1edc1401ac48301fdfd9491b2` [Multipropositional assembly](research/representation/assembly.json) (`assembly`)
- `luther:e0fd95fc98c471c27ccb@3416cf4b2674e61b9e75dd62991235f70eff0a69a0d0b4414b6a97cf682542a5` [Notation density](research/representation/density.json) (`density`)
- `luther:cacb550f84419e0006e1@d7b80048fa6d452f106c74ad99e8e938bc33e87411e9c52984d96f85a3dc11f9` [Fabrication jig](research/representation/jig.json) (`jig`)
- `luther:b3fe9f9c12266324a1b4@774464d58188fe6a0389701c7660babd84c2ab303759d2e85625a8c12eea7e71` [Janus bit parallelism](research/representation/bitparallel.json) (`bitparallel`)
- `luther:4bd22834a3888b26fda6@3a0af19f6046df30fdbcb5722f2eb567ba78017a4c6c57f710cdf2591133dfe6` [Notated runner track](research/representation/track.json) (`track`)
- `luther:25bc98a5403ab807a910@404540d2f3f25b28235b47c7ef9134f182a36a854d40bfe71538ae068696aff2` [Incremental insertion](research/representation/insertion.json) (`insertion`)

## Constructing Luther

- `luther:2a3dc0e7b15e04817992@d7469a4c6f55d892442b832dbf022037be4c73829d79f2c0c619d8edfaf92eb0` [RHA Compendium Fully Enumerated and Linked](luther/construction/root-promise.json) (`root-promise`)
- `luther:bb0ba6e31bbfdc88a33a@e69084e27b1fa9c2ab4958c29619fa9853634af288ac63d7486133d9299d789b` [Population census](luther/construction/census.json) (`census`)
- `luther:a0ed09271f6e75791bb4@7304e03166e0d6b60a0602616068d971cd108e856642bfdfb25903697be2e893` [Independent expectation](luther/construction/independent.json) (`independent`)
- `luther:74a61be33a64e2a82b8b@0580fdd35716c5fe69176b4876c535fc5d52dd277997e51e2c57e53d1d9c0b04` [Linked](luther/quipu/linked.json) (`linked`)
- `luther:a9aba74d96b412989f17@36b6aa89b5530a4d8852c73d74768ddd9729a972de4b6b168a01a19992b54710` [Quipu occurrence](luther/quipu/occurrence.json) (`occurrence`)
- `luther:a14c6c2bef8dbd40bcdb@c6c507a3794f099bb7170268b30c79c1274c73418d3e0eace7655a94d0bac620` [Recovery test](luther/construction/recovery-test.json) (`recovery-test`)
- `luther:cbc9c9a53e46d18939ec@4391df54c26a69af37d94d91e43c37c0dbef6bc3d491f625cf047e68b08b643c` [Recursive Negative Construction](luther/construction/recursive-construction.json) (`recursive-construction`)
- `luther:9864ccedcff5b96d6994@1d93bb344a0f484245cbbce21d4c28ee773900a718c83a79415ecd623252d685` [Required predecessor](luther/construction/predecessor.json) (`predecessor`)
- `luther:47048cd27b15bbf619f2@072d37835fcddcd3e0c7cf8f48c3262699a408c2df7e6f40ce5a48c580534ecb` [Daedalus and self-generation](luther/construction/self-generation.json) (`self-generation`)
- `luther:ab801062445df517ef84@1528c80218df8b92c2c9c1f247b597fef78b087916a718393d26a666d1424b1e` [Limits of self-generation](luther/construction/limits.json) (`limits`)
- `luther:8020b914860880c4a0f3@4c11bd154d5484d224418926f6f790dff8f2c39d82e7ca7e1f449247de767a5e` [Minimum generative contract](luther/construction/sufficiency.json) (`sufficiency`)
- `luther:c0d57fbe4e0978e3f0b0@0e4c92443ea18adf8f92a24a3220260459135bda37582252821ff99e7fb3c05e` [Structural correspondence](luther/construction/correspondence.json) (`correspondence`)
- `luther:091bd4018f86f364f94e@114a68b145ce82c634f36a2a033ee725bec71ffda9c777eb6d482f04d5bdc047` [Inversion](research/investigations/inversion.json) (`inversion`)
- `luther:81d21297422a3321e44c@948c4d89e77b3b44fd8193afd3cf3b39f0d4b70b1f000dbf948c8b78a6293bb9` [Directional maximum](research/investigations/opposition.json) (`opposition`)
- `luther:1d78f920f9842a92366c@b3e7bc1b2b71d898421d8e014b82bc9ca105fab52f12245e6966d6ab1d72be70` [Preserve settled obligations](luther/construction/preserve.json) (`preserve`)
- `luther:cd529a3947d509040070@1340707b5547d778b223f7eb714dec99adfaab87392f2b23f02447bf2f6be8b6` [Authority](luther/construction/authority.json) (`authority`)
- `luther:dd323671ccd1889aa297@cafd9c3d2954e54b8a6467467231db520a65d4dcaa7aa55ba7d6bbc5ef872cd8` [Forward recovery after regress](luther/construction/reverse-check.json) (`reverse-check`)

## TestGen paths

- `luther:7a3a7dd426d9f2dd0fe7@78bbbb3777325890c8246812d2d9594a6c1a704f2dd0b6a09e22c0b824821a46` [TestGen through Patrons](construction/testgen/actor-testgen.json) (`actor-testgen`)
- `luther:f000b0c90571fdb7f573@987f42afd2343cb42080b5f653ed8cc6d80e884d42fc84da4b52da76d8b5db80` [Mechanical TestGen](construction/testgen/mechanical-testgen.json) (`mechanical-testgen`)

## Hypothetical use cases

- `luther:5a77d9bc27199be1cb99@ac90c30ee31bc49856317603428b3522f223aebc7b16aa43633040299e2dc246` [Division of work between Hecate and Megistus](applications/cases/work-pair.json) (`work-pair`)
- `luther:90af65c37605c8bd949d@5d84a6f02c28e329a124c9479c0e34d991a2651727e84bc1f53133913775f841` [Quote a print order](applications/cases/use-bill.json) (`use-bill`)
- `luther:4a385cc2970eec321c7b@757a032b3cae4cd20824ec3a3985a36f724ff29a9dd3150794e0558c7b653a7f` [Condense a return policy](applications/cases/use-guide.json) (`use-guide`)
- `luther:2a34164f231b4cec1284@4da6ffc815d426f458b3b503b5fb05fc93405e42379e6f5587b490dff3eda65f` [Update a stock display](applications/cases/use-stock.json) (`use-stock`)
- `luther:dc8612db47f9dbed5a5a@d2c7d808979fbfc176af1faa10d2b3342ab5fcd959540c86541f451237602b51` [Repair a parking charge](applications/cases/use-fix.json) (`use-fix`)
- `luther:c7ab70304271c5f924da@39be4f99a55e89ede115d2d4ce27402a89d464c1d64c1d0d33f136f8b09d1f1f` [Stage a reporting migration](applications/cases/use-stage.json) (`use-stage`)

## ArtifactGen and Archimedes

- `luther:d6050e2e896c56100bbe@7520c9e77f100ff39fa6524b7ada2b0ad09edf10a00861248220d0fd2e050642` [ArtifactGen](construction/artifactgen/artifactgen.json) (`artifactgen`)
- `luther:fcfcdfac87bfc6abd388@73552ce3590e167be3c5369e653100d749acd3dcc006842c793ed8108302706f` [Decoder and blind pair](patrons/archimedes/decoder.json) (`decoder`)
- `luther:427ac8e5bb02974bf44f@1b23fc50f662bdf627f522553bff05d945700b3c72463171a80088c03d4841fd` [Joint observations](patrons/archimedes/interactions.json) (`interactions`)
- `luther:4232a0d525b42e242c1a@d99481350cb53129699e6135b568006d1ae19ff30cf973884abd352e25fccdaa` [Representative selection](patrons/archimedes/reduce-cases.json) (`reduce-cases`)
- `luther:72cae5c4d109208f6567@c68d499e62bc4356a7fbddd6a20d9f4773408e3f4653c64cf738cafa17c5a072` [Coverage of an explanatory artifact](construction/artifactgen/artifact-credit.json) (`artifact-credit`)
- `luther:6b1d387651f3f32693c7@09f7e23574fc7894925e047fb160190c2a1a8ef1094cf6fd0842ba19e2e8f1fe` [Transfers among Hecate, Janus and Daedalus](patrons/transfer-register.json) (`transfer-register`)
- `luther:f09bda75396563b59861@8d869ef6390fea9501111c315a566b3b80cefb8454551ec349b2efdf6ece5b1d` [ResearchGen](research/investigations/researchgen.json) (`researchgen`)
- `luther:5b7fe7604ac376a39be8@da7b0be42043a00f4e00638d281869269f93e113ddce437654841fddbad0ef9e` [Multipropositional generation experiment](research/investigations/gemma-study.json) (`gemma-study`)

## Specification and comprehension

- `luther:0e62e75acbb16241ba2e@b3a6e40dd22ac72b296bb078324eb8b47a6035fe9ea969bf389fa69985239efc` [Recipient](construction/specification/recipient-entity.json) (`recipient-entity`) — The component, system or person that must receive or use a result.
- `luther:5e7f6d5a11b1ea386071@13cf668f1371f7035d40f2902377f20cb4a4f6d12fe3b8e23c98ae6a6af38479` [Corruption](verification/controls/corruption.json) (`corruption`) — A deliberate or accidental change that violates a protected obligation.
- `luther:e875a4e9dfea95fbb86c@eadc54a91d0adaf4527652f60ea768cea6c676075510ae44b02c44e35d2c4f78` [Lawful variation](verification/controls/lawful-variation.json) (`lawful-variation`) — A change that preserves the required behavior and should remain acceptable.
- `luther:c28bb63abf1be8c3fafd@ed26224b608bcf0d875b65e4fcd8e87366bd652dee93a409a780859268cc8483` [Authority and evidence](verification/evidence/source-rule.json) (`source-rule`)
- `luther:c4711a308dafe24b8f8f@bf925173f5257c9b3ea9b1ec4de1eb9e647e528d6e4ea95bbd8cc187d9ceb3a7` [Instruction order and observed order](constellation/operation/order-conflict.json) (`order-conflict`)
- `luther:f7efe003584d08bc377d@46989b2c5f54d06f9bc25c1c901e2f381f59bd6e640b3c71750a697fefe9441a` [Recovery and continuation](constellation/recovery/recovery-continuation.json) (`recovery-continuation`)
- `luther:e6f39b7213093755c8dd@9b85b8fcc70c6646a282c50f226fa2bc89de03a4c8ab392bb020fa653a26f50d` [Constellation installation and first commission](constellation/operation/first-use.json) (`first-use`)

## Research and development

- `luther:4416e6b59af2d991e346@e12d215f3ee6a0d8e3f4947f5752ea26f63d0df77e116cd11ef59049788447ef` [Atlas and architectural reconstruction](research/proposals/atlas.json) (`atlas`)
- `luther:7ff1432cecbc5f55c844@b52c035b5b959c101af803eb8786bb6be70c066c78171e07bc9fa18d4058058e` [Executable superlativity table](research/proposals/executable-table.json) (`executable-table`)
- `luther:82d4095cb6a670eb5a6a@49b6ebb41d35ff7c0d9e6ca10ea7ee749d156028d62540e84a1b84517f01cd96` [Superlative Bloom](research/proposals/bloom.json) (`bloom`)
- `luther:e192d114ee3f3ad0107b@bbe7fb1e4d0deefea1ddbdc69a9b790e2b2b73ec6f207de9670f38daa4cbfc98` [Asynchronous production and consumption](research/proposals/async.json) (`async`)
- `luther:ecc70f0258c7eb2828cc@cab344b171876541618fe987358fc278206d8f0d3129e027c6eaa6dd7ecd4f7e` [Semantic compaction](research/proposals/semantic-compaction.json) (`semantic-compaction`)
- `luther:4428e7d49e9c6e6823a7@711162f2974f7672e9fd2d18607182f3856b052d0f5189aa2d0df8bebd915ca1` [Superlative generation](research/proposals/superlative-generation.json) (`superlative-generation`)

## Constellation operation register

- `luther:1b2b97f6408c5e636921@1707feedd7aca3eca8b445c6b42152d45e60622fa646b3fba60b3b322d6244fa` [chiron.install](constellation/ports/chiron/port-chiron-install.json) (`port-chiron-install`)
- `luther:b00413c2d93cd3f2ad1e@9944c47541e5de63fea8ebfc4b1d10d5dbd494d0a27ed713cc71219cad55e00c` [horus.admit](constellation/ports/horus/port-horus-admit.json) (`port-horus-admit`)
- `luther:39c23f7c3635c210c3c6@bab990e327297782c154a75db314f2cb2b7f7311092547b1f2f101d90228f9b0` [horus.epochs](constellation/ports/horus/port-horus-epochs.json) (`port-horus-epochs`)
- `luther:2cf048635872fb7e5bbc@ba5eb19f71f7295c3a115d7c30c8ca4933a0ae9d83b143bdff25df8ffea3c830` [hecate.enumerate](constellation/ports/hecate/port-hecate-enumerate.json) (`port-hecate-enumerate`)
- `luther:c6a36fee18c9a2045b7e@bec52036f92ca8bf55a6ececf06c218ef591b02b42e05af8021280cf3d5dad3b` [megistus.testgen](constellation/ports/megistus/port-megistus-testgen.json) (`port-megistus-testgen`)
- `luther:0995c5ac9856a06bcf30@15113a8098a41512e48ce8e7b7c966e4b9daa5215db83efa00b4c077e0eae0d3` [horus.born](constellation/ports/horus/port-horus-born.json) (`port-horus-born`)
- `luther:36ab12091143512f3e4c@a86ac329616b0c901d42ff0f7855de33f9516558b567636beffdb8d681639c05` [megistus.plan](constellation/ports/megistus/port-megistus-plan.json) (`port-megistus-plan`)
- `luther:2970f65cd7c28e13304f@c013c044d9348cfbc9aca81544fd2ae56193fb20a8bb0e21d7c0e97708b6624f` [megistus.code](constellation/ports/megistus/port-megistus-code.json) (`port-megistus-code`)
- `luther:67bbd20f399ceb63095b@7be18470de72791e47627fca908ed1baaa01bf70a21e998b052c083ddc1f1aa4` [horus.epoch_join](constellation/ports/horus/port-horus-epoch-join.json) (`port-horus-epoch-join`)
- `luther:63a7c1b6d149f151e43d@90c684585106fd370291c33ee1ae52001684b7ab5fb9c9117962f88192cc81a4` [horus.epoch_qualify](constellation/ports/horus/port-horus-epoch-qualify.json) (`port-horus-epoch-qualify`)
- `luther:b335bcbbf77790dfaef8@a4f35f5c519ac4de2db135bfc5e16dd2789bf98946b2df0f110d79678fe80b03` [ada.checkpoint](constellation/ports/ada/port-ada-checkpoint.json) (`port-ada-checkpoint`)
- `luther:f0923289f63f0a724bcc@25f1efa4ed65f35bd9ff9645b9ee9b36d8a8f4702ad05be661fbd5fcc129190e` [janus.compare](constellation/ports/janus/port-janus-compare.json) (`port-janus-compare`)
- `luther:bb62e08fa89656b154b8@991dbcf8e6dacc0e6e75ac6b37fcc804120c0e98e8a83b67677629d39c2f39f4` [ariadne.audit](constellation/ports/ariadne/port-ariadne-audit.json) (`port-ariadne-audit`)
- `luther:e889cd91454cfb493e76@2f7ac179d8ee3b94bb5d4ec338cd83dd357cc8c4675ca41dc5978d4f6c785d0e` [horus.flash](constellation/ports/horus/port-horus-flash.json) (`port-horus-flash`)
- `luther:192280b6d18707476ac4@33ce96240e8504719f5644058a00e0a0d199cf554326451f6dcd66e8f9b073a6` [horus.reopen](constellation/ports/horus/port-horus-reopen.json) (`port-horus-reopen`)
- `luther:9d08f74ccba5631e7856@62fb45981f94044e660eb349a23c4ee8d2152e647bc8a07dd473db21310050f0` [horus.defer](constellation/ports/horus/port-horus-defer.json) (`port-horus-defer`)
- `luther:a27ce7f06a394c6df88f@112e6521b5b5faf869afee454fe86101080bab13d161d98943ef4e8262c9e24a` [horus.resume](constellation/ports/horus/port-horus-resume.json) (`port-horus-resume`)
- `luther:4c008135cf9ef1c850b1@a104c1c0f81d84b742d406df139665b0ad40b40f67d475a179ff591bf67bc293` [horus.root_join](constellation/ports/horus/port-horus-root-join.json) (`port-horus-root-join`)
- `luther:2e7abaf9ab001c038a78@13e731c65252f64a1c5c517380b7215410a830b6da7f87b5bf9c20f7eed6175d` [horus.reduce](constellation/ports/horus/port-horus-reduce.json) (`port-horus-reduce`)
- `luther:f45edf72e0f2373d3399@97849666b06775e6f755c5229ef657c418fa69f5367b57d1511505788a9a425a` [horus.deliver](constellation/ports/horus/port-horus-deliver.json) (`port-horus-deliver`)
- `luther:22926dc9e5267fab8ad8@5a7eb7ed5f9b85159967d7fa85a9fcebbc814773891c1467282c894ece980235` [horus.reproduce](constellation/ports/horus/port-horus-reproduce.json) (`port-horus-reproduce`)
- `luther:216187c0c2afc1e62b44@7d2686db16c067158c7eb3a698aa046b76e00b89ce02cca20b7e82f0eb752957` [horus.settle](constellation/ports/horus/port-horus-settle.json) (`port-horus-settle`)
- `luther:0ee80c5420b53062539c@56e2aaa7a9e57af4a62b3bcdde8587c020ef3d038ac82a36dccaeb1506aa94f3` [horus.partial](constellation/ports/horus/port-horus-partial.json) (`port-horus-partial`)
- `luther:70e2df30eb4dd3a9a761@4b0980c227638faf9349315432b2df83af90b2cff1a04790c9313df8e226a59d` [horus.port_contract](constellation/ports/horus/port-horus-port-contract.json) (`port-horus-port-contract`)
- `luther:9e3ac3eb349d4a42cb2f@3778c8971a76b0ef4fea3a14ba25844b24f3612ff5d6dfdda2baf3da1bc76f45` [megistus.root_integration_testgen](constellation/ports/megistus/port-megistus-root-integration-testgen.json) (`port-megistus-root-integration-testgen`)
- `luther:269c070651e5f5e68be0@2cfef52f1832debf824d987b32ebf7e878a7ef9c6aeef39efd62aae17786a54f` [horus.swarm_dispatch](constellation/ports/horus/port-horus-swarm-dispatch.json) (`port-horus-swarm-dispatch`)
- `luther:8685ec7f2ee6c8fc0e36@7c4f54869cdd552b9b09697555bb2da03da1fc7d46520bfe98a3a2ac5df5fd0b` [horus.swarm_collect](constellation/ports/horus/port-horus-swarm-collect.json) (`port-horus-swarm-collect`)
- `luther:56bf3862f6b3155a8c65@eb684911509f3b601afc034d71c480fd0ecabcccb94b170e3585dab071e8871d` [horus.wire](constellation/ports/horus/port-horus-wire.json) (`port-horus-wire`)
- `luther:db72391b028e856b9fa9@711b5302697e3e7419aa6c040b76b8b20345da44a9c00d04e10b7a21e55d95f9` [megistus.wire_gate](constellation/ports/megistus/port-megistus-wire-gate.json) (`port-megistus-wire-gate`)
- `luther:5a582dee5ce04f0234d5@6205957f1051d7288896cc50878d65a408096633a10adc5dc569c36a905a91f7` [horus.intervene](constellation/ports/horus/port-horus-intervene.json) (`port-horus-intervene`)
- `luther:2dbeb5ad9fb3630297a5@230fd547f77375de9667752d536f7cec3ca17817cfa2c2cf6efc375aabeb8989` [daedalus.construct](constellation/register/op-daedalus-construct.json) (`op-daedalus-construct`)
- `luther:d679992c452149332865@955561a8edd2568b3de51301b50efe104e00440231a4db2c340e8f2f4b38813b` [archimedes.distinguish](constellation/register/op-archimedes-distinguish.json) (`op-archimedes-distinguish`)
- `luther:b9b4d15b2cf32258c7e4@2f8a9be6ed50906e3fe6b6b2b01e1641596ccbb7eeaaf70b4e4d2c4260c134b9` [legis.compile](constellation/register/op-legis-compile.json) (`op-legis-compile`)
- `luther:e821a9ab6ae5a719af56@b156be0990852b288be19d09941b49c68da7118c24548e61b0a22684e730ac46` [horus.run_suite](constellation/register/op-horus-run-suite.json) (`op-horus-run-suite`)
- `luther:26162896f537b91dbe32@1fcb14fede151479aeb291313acf6864fef347645d73f0e0e3e3730f9f5f870c` [false_battery](constellation/register/op-false-battery.json) (`op-false-battery`)
- `luther:c5f0f4ca23cafbbcf646@3d3c99d9f23c015f650b0585b9d25ea860269f07c3eeb26fb05229800223afb5` [supergit.capture](constellation/register/op-supergit-capture.json) (`op-supergit-capture`)
- `luther:a61d9f7af9935bbcdfca@39d3ae57695bc08110afb1eef114ee196c33d7f7b179133e839bbefe8ee3ced1` [chiron-ledgers.record](constellation/register/op-chiron-ledgers-record.json) (`op-chiron-ledgers-record`)

## Technological Charter

- `luther:33e1ac2368c3dd035607@ab51867158cff01bc5c14f1ca3b0015c23bfa318c1368eaf41bbd54ea56e0cb6` [The RHA Technological Charter](foundations/charter/rha-techno-charter.json) (`rha-techno-charter`) — RHA externalizes engineering reasoning into procedures that can exchange and examine each other’s work. The same decomposition can help a small model undertake more complex work and expose where an implementation diverges from the commission. Comparative gains require evidence.
- `luther:ef36fea59e8cf71901a4@bdca1dd52d2f7fc910328337b2d83f7fc634cd87d76c5c4783a56ba28ba00798` [The Externalization of Engineering Intelligence](foundations/charter/rha-techno-capability.json) (`rha-techno-capability`) — Separate inference from the work of selecting, preserving and checking each assignment.
- `luther:0eeb8a0fbf6e527bbab6@93b55b45b9374cf786665a1c8f44f2e4b58f3e0feaefee60eaf13280ddbd5006` [The Engineering of Specifications](foundations/charter/rha-techno-workshop.json) (`rha-techno-workshop`) — Workshop develops the specification itself. An unresolved choice returns to the authority that owns it.
- `luther:ede704d0225666b1201a@e9110a417ccd8e111b0e36c5f7ecc5c73392fcf8f0686eee0243aeb85fe5cfa8` [The Composition of Patron Intelligence](foundations/charter/rha-techno-exchange.json) (`rha-techno-exchange`) — A Patron exchange is defined by what the recipient can do with the result. Each direction has a separate duty.
- `luther:492b4da06d41d2e94bdf@b5d715418bb8551dbda12a91724185f3079cd2c5d08dc0b5f1da6923e6e57e2f` [The Architecture of Continuation](foundations/charter/rha-techno-continuation.json) (`rha-techno-continuation`) — Lovelace selects the next attainable effect and routes discrepancies back to the responsible decision.
- `luther:050a6dfbd7cb7ee48464@3894ef762526a068d56a6c6b3e1e8cb7cc470a57ddfd681852b77b8f15ec6bb5` [Congruency, Fidelity and Reliability](foundations/charter/rha-techno-fidelity.json) (`rha-techno-fidelity`) — Downstream artifacts can agree and still inherit the same upstream mistake. Trace the promise through to its recipient.
- `luther:9a645c0f69ea68813a79@4475550ba23eac848777e08936c6fd42a1bbed7719997f1f63b5fd1c55256f3e` [The Complete Engineering Undertaking](foundations/charter/rha-techno-example.json) (`rha-techno-example`) — Follow a duplex print job from an ambiguous tariff through a billing rule to the amount on the invoice.
- `luther:76749d515f261ed1942e@18ea483aa260f2ea34a5494314aa8ea6f7066451cb432700dd8f6d3657483f1c` [The Competitive and Economic Proposition](foundations/charter/rha-techno-competition.json) (`rha-techno-competition`) — Compare total expenditure per accepted undertaking across local, remote and mixed intelligence.
- `luther:c81af141844c0009c76d@aec544f98fd2903b4ab4538f9976a162038fdc374430638b8258ca9cb96e5476` [The Demonstration of Technological Advantage](foundations/charter/rha-techno-evidence.json) (`rha-techno-evidence`) — Test the contribution of directed exchanges by removing selected transfers under comparable conditions.
- `luther:1ce4079d83c7ee26af38@cba34767bd4ec02fc397008beb28107d4ecbb7ce90033e8b57b14cd30c989940` [Instructions for Interpreting the RHA Portfolio](foundations/charter/rha-techno-reader.json) (`rha-techno-reader`) — Identify the subject, authority, operation, recipient and evidence before drawing conclusions about RHA.

## Control and reliability

- `luther:be92a6e2e364a6848a88@fbf7da6b291756d177a8da5e7cc1a54c00a09861df8ec32f96b2e4afac915f7b` [Governor](foundations/control/governor.json) (`governor`) — A governor uses observations of a running system to regulate what the system does next. In Constellation, Ada Lovelace governs which continuation may proceed for a particular caller.
- `luther:fe544de2cf997e5f17b5@1b5e65a35e1e1dd15e45bb6da6e9fb071865450b9c77c4a70f80f3449b8d1177` [Control theory](foundations/control/control-theory.json) (`control-theory`) — Control theory studies how a system behaves when a controller chooses actions from observations to meet an objective under disturbances and uncertainty.
- `luther:cdb3f1dd28ced645254f@59a5317fe9e4e98e0270b9bb78cec22ceee432ecd0bae635abb15263e3af1d04` [Automated recovery and self-healing](foundations/control/automated-recovery.json) (`automated-recovery`) — Automated recovery uses a detected condition to restore a specified property. That property might be a correct value, a legitimate state, an available service or a repaired program.

## Skill supplements

- `luther:af0267a2ce80e6f59377@b1243cd857c7a26312e43cc1ddcdf510cbfd1b9d8222c172484191e6f580daf0` [Jacquard’s Loom](constellation/operation/loom.json)
- `luther:7312909f8789f9254d3a@cf3022312684c2cb15c772fdb2b28ccb3d8a02c7cd6e0c9e765c2b167c7244f1` [Using and verifying local intelligence in Loom](constellation/operation/loom-local.json)
- `luther:6ee9b09fef2643d7a460@12b68127720f0c8c1ed7ee3f84313e83d0bf265d102f5f57db51c1bfaa90ea2c` [MacBook installation for Jacquard’s Loom](constellation/operation/loom-mac.json)
