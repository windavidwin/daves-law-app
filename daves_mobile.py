import streamlit as st
import random

# FULLY POPULATED UCC RULES DICTIONARY
ucc_rules = {
    "Valid Contract": "formed when there is a valid offer, an unconditional acceptance, and an exchange of bargained-for consideration. It must have no defenses to formation.",
    "Predominant Purpose Clause (Bifurcation)": "Deciding whether UCC or common law governs is based on 1) contract language, 2) nature of the business, 3) contract reason, and 3) value comparison. Modernly, courts tend to use the bifurcation approach under the 2022 UCC Amendments. Article 2 applies to the goods portion of the contract and the rest CL.",
    "Goods": "Movable at the time it’s identified in a contract. (not raffle, lotto, stocks, insurance)",
    "Merchant": "Deals in goods of a kind, holds themselves out to have particular knowledge and skill, or employs a broker with the specific knowledge and skill. This is an 'or' test.",
    "Firm Offer": "An offer in a signed writing that gives assurance it will be held open. It is not revocable for lack of consideration. If no time is stated, it remains open for a reasonable time, not to exceed 3 months.",
    "Accept or Return": "A consumer legally accepts a vendor's offer and becomes bound by all terms enclosed within a product's packaging by retaining the goods beyond the specified return period.",
    "Open Price Term": "Parties can conclude a contract even if the price is not settled. In such cases, the UCC gap filler dictates the price is a 'reasonable price at the time of delivery.'",
    "Requirements Contract": "where quantity is measured by the buyer's 'requirements' is valid. It means such actual requirements as may occur in good faith, provided no quantity unreasonably disproportionate to a stated estimate or normal prior requirements may be demanded.",
    "Statute of Frauds": "An agreement for the sale of goods for $500 or more is unenforceable without a sufficient written record.",
    "Infancy": "A minor lacks the capacity under state law to bind themselves to a simple contract.",
    "Duress": "Circumstances surrounding the transaction that make the original obligation completely void.",
    "Lack of Legal Capacity": "An inability to form a binding contract, treated as a real defense.",
    "Illegality": "A transaction occurring under circumstances that render the obligation entirely null and void.",
    "Fraud": "Specifically, fraud in the factum (procuring a signature without the party's knowledge of the document's true nature) or fraud in the inducement.",
    "Unconscionability": "The court may refuse to enforce a contract or term if the agreement as a whole is found to be unconscionable, typically involving an absence of meaningful choice and unreasonably favorable terms.",
    "Discharge in Insolvency Proceedings": "A discharge of liability under federal bankruptcy laws bars enforcement of the obligation under state law.",
    "Record": "Information inscribed on a tangible medium or stored in an electronic or other medium and retrievable in perceivable form. It must indicate a contract was made, contain a quantity term, and be signed by the party against whom enforcement is sought.",
    "SOF Exceptions": "1) Specially manufactured goods (only for goods actually produced), 2) judicial admission, 3) part performance, or 4) the Merchant's exception.",
    "Merchant's Exception": "Applies if both parties are merchants, a confirmatory writing is sent within a reasonable time, the recipient knows its contents, and the recipient fails to object in writing within 10 days.",
    "Parol Evidence Rule (PER)": "Terms in a writing intended as a final expression of the agreement cannot be contradicted by evidence of prior, modifications after, or contemporaneous oral agreements. An invoice can serve as a final expression. (subsequent oral modifications are valid for common law)",
    "Merger Clause": "A clause stating the agreement is complete and exclusive, which prevents the introduction of consistent additional terms by confirming the document is a fully integrated agreement.",
    "Ambiguous Terms": "Can be explained or supplemented by course of performance, course of dealing, or usage of trade. The hierarchy of control is Express Terms > Course of Performance > Course of Dealing > Usage of Trade. Industry standard can change.",
    "UCC § 2-207 Basics": "A definite and seasonable expression of acceptance operates as an acceptance even if it states terms additional to or different from those offered.",
    "Additional Terms": "Between merchants, additional terms become part of the contract unless the offer limits acceptance, the terms materially alter the contract, or the offeror objects to the change. Otherwise, they become proposals for non-merchants.",
    "Knock-Out Rule": "Conflicting terms in buyers' and sellers' documents in dispute get knocked out and UCC gap fillers govern.",
    "Conditional Acceptance": "Operates as a counteroffer if acceptance is expressly made conditional on assent to the additional or different terms.",
    "Non-Conforming Goods as Acceptance": "A shipment of non-conforming goods counts as an acceptance of the buyer's offer, and simultaneously a breach, unless the seller specifically indicates that the shipment is offered merely as an accommodation.",
    "Accommodation": "An accommodation shipment is a counteroffer that is denied.",
    "Express Warranty": "Explicitly created through promises, descriptions, samples, or models that are a basis of the bargain. Mere puffery (opinion) does not create a warranty. Ads.",
    "Implied Warranty of Merchantability": "Arises automatically in every sale where the seller is a merchant with respect to goods of a kind. Promises that goods are for ordinary purpose. One-off sales by non-merchants do not count.",
    "Implied Warranty of Fitness for a Particular Purpose": "Arises when the seller knows the buyer is purchasing for a particular purpose distinct from ordinary use. Requires the seller knows the buyer is relying on the seller's expertise.",
    "Disclaimers": "can apply to Implied Warranties, but they cannot disclaim Express Warranties. To be valid, font size, placement, and color text all matter for conspicuousness.",
    "Free on Board (FOB)": "Establishes exactly when ownership, transport costs, and risk of loss transfer from a seller to a buyer.",
    "FOB Shipping Point": "Responsibilities transfer to the buyer the moment the goods leave the seller's facility.",
    "FOB Destination": "The seller retains all risk and costs until the cargo safely reaches the buyer's specified location.",
    "Common Carrier": "Liability transfers to the buyer immediately.",
    "Non-Common Carrier": "Liability only transfers to the buyer when they receive it from a merchant. If the seller is a non-merchant, risk passes as soon as they tender delivery.",
    "Casualty to Identified Goods": "Under UCC §2-613, a seller may be excused if goods identified at the time of contracting are damaged or destroyed without fault before the risk of loss passes. If the loss is total, the contract is completely avoided. If partial, the buyer can either avoid the contract or accept the goods with a price discount.",
    "Excuse by Failure of Presupposed Conditions": "A seller is excused from delay or non-delivery if performance is made impracticable by an unforeseen contingency that was a basic assumption of the contract. A seller claiming excuse must notify the buyer of the delay or non-delivery.",
    "Price Fluctuations": "Increased costs alone do not excuse performance unless the unforeseen contingency completely alters the essential nature of the performance.",
    "Force Majeure Clauses": "Commercial parties frequently supersede UCC default rules by drafting customized clauses to explicitly define what constitutes an excusable event.",
    "Right to Cure": "A seller's right to fix a non-conforming delivery and avoid breach. If the contract deadline has not yet passed, the seller has an absolute right to cure the defect before the deadline expires. If the deadline has passed, the seller is granted a 'further reasonable time' to cure only if they seasonably notify the buyer and had reasonable grounds to believe their initial non-conforming tender would be acceptable (e.g., sending a newer model, or being unaware of a hidden defect).",
    "Shaken Faith Doctrine": "some defects are so sever that they destroy the buyer's faith in the product and simply cannot be cured.",
    "Perfect Tender Rule": "If the goods or the tender of delivery fails in any respect to conform to the contract, the buyer may reject the whole, accept the whole, or accept any commercial units and reject the rest. (Does not apply to Installment Contracts)",
    "Acceptance of Goods": "Legally occurs when the buyer signifies the goods are conforming, fails to effectively reject them after a reasonable opportunity to inspect, or acts inconsistently with the seller's ownership.",
    "Rejection of Goods": "Must be made within a reasonable time after delivery or tender and requires seasonable notification to the seller. Crucially, a buyer must have a reasonable opportunity to inspect the goods before a rejection is valid.",
    "Revocation of Acceptance": "A buyer may revoke acceptance of nonconforming goods if the nonconformity substantially impairs its value to the buyer, provided the goods were accepted on the reasonable assumption the defect would be cured, or if the defect was difficult to discover.",
    "Anticipatory Repudiation & Adequate Assurance": "When a party clearly indicates an intention not to perform, the aggrieved party may suspend their own performance. If reasonable grounds for insecurity arise, a party may demand in a record adequate assurance of due performance; failure to provide assurance within a reasonable time (not exceeding 30 days) operates as a repudiation.",
    "Direct Damages": "These cover the immediate loss in value of the breaching party's performance. Calculated as the difference between what was promised and what was actually received, or the market value of the uncompleted work.",
    "Consequential Damages": "These cover indirect, but foreseeable, losses that occurred as a result of the breach. This typically includes lost profits or missed business opportunities that the breaching party knew or should have known would happen. Only buyers can recover consequential damages under Article 2; sellers cannot.",
    "Seller's Action for the Price": "An extraordinary remedy allowing the seller to recover the full contract price. It is strictly limited to cases where the buyer accepted the goods, the goods were lost or damaged after risk of loss passed to the buyer, or the goods are identified to the contract and cannot reasonably be resold.",
    "Seller's Resale Damages": "A seller may resell goods in good faith and in a commercially reasonable manner and recover the difference between the contract price and the resale price, plus incidental damages.",
    "Lost Profits": "often too speculative to calculate",
    "Lost Volume Seller": "If the standard market measure of damages is inadequate to put the seller in as good a position as performance would have, the seller can recover the lost profit (including reasonable overhead) they would have made from full performance.",
    "Buyer's Cover Damages": "A buyer may make, in good faith and without unreasonable delay, any reasonable purchase of substitute goods, recovering the difference between the cost of cover and the contract price.",
    "Mitigation of Damages": "A non-breaching party has a legal obligation to use reasonable efforts to avoid or minimize damages. Failure to mitigate defeats a claim for consequential damages (but not expectation damages).",
    "Incidental Damages": "These cover commercially reasonable expenses incurred by the non-breaching party as a direct result of the breach (e.g., costs of inspecting, transporting, storing, or returning rightfully rejected goods).",
    "Statute of Limitations": "a plaintiff has exactly four years to commence an action for breach of a sales contract. This four-year clock starts ticking when the cause of action accrues, whether or not the plaintiff is aware of it. Therefore, if a good contains a hidden defect that does not manifest until more than four years after the sale, the buyer is completely barred from bringing a breach of warranty action.",
    "Requirements of Negotiability": "To be a negotiable instrument, an obligation must be a written, unconditional promise or order to pay a fixed amount of money, payable to bearer or to order, payable on demand or at a definite time, and contain no extraneous non-monetary undertakings.",
    "Instrument Conditions": "Extraneous conditions destroy negotiability because they are performer-specific.",
    "Representative Signatures": "Watch out for representative signatures (e.g., 'A as Co. Pres.') regarding exactly who holds personal liability for the instrument.",
    "Holder in Due Course (HIDC)": "A holder who takes an instrument utilizing the VEgAN elements: for Value, in Good faith, and Absence of Notice that it is overdue, dishonored, altered, forged, or subject to a third-party claim or defense.",
    "Value vs. Consideration": "Value is not the same as consideration. A promise to do something in the future has no 'value' for an HIDC until that future promise actually vests or happens.",
    "HIDC Protections & Real Defenses": "An HIDC takes the instrument free of standard personal contract defenses, but remains subject to 'real defenses' (infancy, duress, lack of legal capacity, illegality rendering the obligation void, and discharge in insolvency proceedings).",
    "HIDC vs. Fraud": "An HIDC Bona Fide Purchaser (BFP) cuts off liability for fraud committed by the party that sold the HIDC the instrument (e.g., if fake goods were delivered).",
    "Shelter Rule": "A purchaser of a negotiable instrument who fails to qualify as an HIDC (e.g., received it as a gift) acquires all the enforcement rights of their transferor, including the transferor's HIDC rights.",
    "Secured Transaction": "A loan or credit arrangement where the borrower pledges personal property (collateral) to secure a debt.",
    "Attachment of Security Interest": "Enforceable against the debtor only when the secured party gives value, the debtor has rights, and the debtor signs a security agreement with description of the collateral.",
    "Composite Document Rule": "A separate document explicitly labeled 'security agreement' is not strictly required; all relevant loan documents may be examined together to determine if a security agreement exists and a security interest was agreed upon.",
    "Perfection vs. Attachment": "If you have a proper security agreement but fail to perfect it (e.g., by not filing public notice), the unperfected agreement is still a valid traditional breach of contract remedy against the debtor.",
    "Descriptions": "Filing notices must describe collateral by specific categories (e.g., 'store shelves') or use VINs/legal real estate descriptions. Vague terms like 'inventory and real estate' are legally insufficient.",
    "Purchase Money Security Interest (PMSI)": "A PMSI from a retailer to a consumer (e.g., financing a fridge directly through Best Buy) automatically perfects upon attachment without the need to file.",
    "Thief/Consignment Rule": "A thief only possesses goods; they do not have legal title. Therefore, a store owner cannot attach security rights to stolen goods."
}

# --- App Logic & State ---
if 'term' not in st.session_state:
    st.session_state.term = random.choice(list(ucc_rules.keys()))
    st.session_state.ask_term = random.choice([True, False])
    st.session_state.answered = False

# --- UI Layout ---
st.markdown("<h1 style='text-align: center; color: #003366;'>DAVE'S LAW</h1>", unsafe_allow_html=True)
st.markdown("---")

current_def = ucc_rules[st.session_state.term]
correct_answer = st.session_state.term if st.session_state.ask_term else current_def

# Question Prompt
if st.session_state.ask_term:
    st.subheader("Identify the Rule Name for this definition:")
    st.info(current_def)
else:
    st.subheader("Provide the definition for this Rule:")
    st.info(st.session_state.term)

# Form for User Input
with st.form("guess_form"):
    guess = st.text_area("Your Guess:", height=100, disabled=st.session_state.answered)
    button_label = "Next Question" if st.session_state.answered else "Submit Guess"
    submitted = st.form_submit_button(button_label)

# Handle Button Clicks
if submitted:
    if not st.session_state.answered:
        st.session_state.answered = True
        st.session_state.guess = guess
        st.rerun()
    else:
        # Reset for next question
        st.session_state.term = random.choice(list(ucc_rules.keys()))
        st.session_state.ask_term = random.choice([True, False])
        st.session_state.answered = False
        st.rerun()

# Display Feedback
if st.session_state.answered:
    # Calculate score
    guess_words = set(st.session_state.guess.lower().split())
    answer_words = set(correct_answer.lower().split())
    if not answer_words:
        score = 100.0
    else:
        score = round((len(guess_words.intersection(answer_words)) / len(answer_words)) * 100.0, 1)
    
    st.success(f"**CORRECT ANSWER:**\n\n{correct_answer}")
    st.metric("Correctness", f"{score}%")