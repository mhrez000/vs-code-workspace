from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
data_chunks = [
  {
    "title": "Comprehensive Car Insurance Product Disclosure Statement",
    "text": "Welcome and thank you for choosing AAMI. This Product Disclosure Statement (PDS) is an important document that tells you information you need to know about your policy."
  },
  {
    "title": "Key Information About AAMI Comprehensive Car Insurance",
    "text": "Type of insurance: This policy provides comprehensive cover for your car. What we pay: The most we will pay for any one incident is the amount covered for your car as shown on your certificate of insurance..."
  },
  {
    "title": "What We Cover",
    "text": "Accidental loss or damage to your car during the period of insurance. Examples include hail, storm (including cyclone), fire, theft, and collision. We also cover your legal liability for damage to other people’s property arising from the use of your car."
  },
  {
    "title": "Additional Cover That Comes With Your Policy",
    "text": "There are some additional covers that come with your policy for no extra cost. See section 5 ‘Additional cover that comes with your policy’ on page 29 for more information."
  },
  {
    "title": "Optional Cover You Can Pay Extra For",
    "text": "There are some optional covers that you have to pay extra for. If an optional cover applies to your policy, it is shown on your certificate of insurance."
  },
  {
    "title": "Making a Claim",
    "text": "We understand that experiencing loss or damage or having a claim made against you can be stressful. Here’s what to do: Step 1: Make sure everyone is safe..."
  },
  {
    "title": "Important Things to Know Upfront",
    "text": "Before we get into the specifics of your policy, there are important things to know upfront. This includes information about your contract with us, communicating with you electronically..."
  },
  {
    "title": "Comprehensive Car Insurance Product Disclosure Statement",
    "text": "Welcome and thank you for choosing AAMI. This Product Disclosure Statement (PDS) is an important document that tells you information you need to know about your policy."
  },
  {
    "title": "Key Benefits of Choosing AAMI",
    "text": "By choosing AAMI you can: Manage your policy using our AAMI App or online, Make a claim 24/7 by calling 13 22 44, using our AAMI App or online, Call 13 22 44 or chat online with the AAMI Virtual Assistant for extra support."
  },
  {
    "title": "Important Information About This PDS",
    "text": "The information in this PDS is current at the date it was prepared. From time to time, we may update some of the information in this PDS that is not materially adverse to you without notifying you."
  },
  {
    "title": "Key Information About AAMI Comprehensive Car Insurance",
    "text": "Type of insurance: This policy provides comprehensive cover for your car. What we pay: The most we will pay for any one incident is the amount covered for your car as shown on your certificate of insurance..."
  },
  {
    "title": "What We Cover",
    "text": "Accidental loss or damage to your car during the period of insurance. Examples include hail, storm (including cyclone), fire, theft, and collision. We also cover your legal liability for damage to other people’s property arising from the use of your car."
  },
  {
    "title": "Additional Cover That Comes With Your Policy",
    "text": "There are some additional covers that come with your policy for no extra cost. See section 5 ‘Additional cover that comes with your policy’ on page 29 for more information."
  },
  {
    "title": "Optional Cover You Can Pay Extra For",
    "text": "There are some optional covers that you have to pay extra for. If an optional cover applies to your policy, it is shown on your certificate of insurance."
  },
  {
    "title": "Making a Claim",
    "text": "We understand that experiencing loss or damage or having a claim made against you can be stressful. Here’s what to do: Step 1: Make sure everyone is safe..."
  },
  {
    "title": "Contents and Important Information",
    "text": "Contents: 1. Important things to know upfront, 2. What we cover – the basics, 3. Things we don’t cover... Please contact us for a free copy of the Car Insurance Additional Information Guide."
  },
  {
    "title": "Important Things to Know Upfront",
    "text": "Before we get into the specifics of your policy, there are important things to know upfront. This includes information about your contract with us, communicating with you electronically..."
  },
  {
    "title": "Your Responsibilities",
    "text": "You must take steps to prevent loss or damage, keep your car well maintained, follow all the terms and conditions of your policy, provide honest and complete information for any claim..."
  },
  {
    "title": "When You Need to Contact Us",
    "text": "During the period of insurance, you must tell us as soon as possible if there are any changes to your driver's license, convictions, insurance history, car details, or listed drivers."
  },
  {
    "title": "Excesses That Apply When You Claim",
    "text": "An excess is the amount you pay towards the cost of your claim for each incident covered by your policy. The total excess you are required to pay is determined by the circumstances of your claim."
  },
  {
    "title": "Types of Excesses",
    "text": "Standard excess, AAMI Flexi-Premiums excess, Age excess, Driver history excess, Inexperienced driver excess. Refer to the Car Insurance Additional Information Guide for more information."
  },
  {
    "title": "How to Pay Your Excess",
    "text": "You can pay your excess directly to us, have it deducted from your claim payment, or pay it to the appointed repairer or supplier."
  },
  {
    "title": "When Your Excess Will Be Waived",
    "text": "Your excess will be waived if you were not at fault for the accident, you can provide the at-fault driver's name, address, and vehicle registration number."
  },
  {
    "title": "What We Cover as Your Car",
    "text": "We cover your car as described on your certificate of insurance, including accessories and modifications that are fitted to your car."
  },
  {
    "title": "What We Don't Cover",
    "text": "We don't cover fuel or lubricants, baby capsules and child seats (except as covered under 'Baby capsules and child seats'), or lost car keys."
  },
  {
    "title": "Accessories and Modifications",
    "text": "An accessory is an addition to your car that doesn't enhance performance or change structure. Modifications are alterations made to the manufacturer's standard body, engine, suspension, wheels, or paintwork."
  },
  {
    "title": "Who We Cover",
    "text": "We cover you or anyone you authorise to drive your car, subject to the conditions and exclusions of your policy."
  },
  {
    "title": "Things We Don't Cover",
    "text": "We want to be upfront about what is not covered under your policy. Please read this section carefully."
  },
  {
    "title": "General Exclusions",
    "text": "We don't cover damage, loss, cost, or legal liability caused by or arising from certain events or situations, including agreements, alcohol/drug use, asbestos, biological/chemical pollutants, and more."
  },
  {
    "title": "Vehicle-Related Exclusions",
    "text": "We don't cover damage or loss caused by incorrect fuel usage, intentional/deliberate acts, motor sports/similar activities, reckless acts, replacement of non-damaged parts, and more."
  },
  {
    "title": "Other Exclusions",
    "text": "We don't cover loss or damage caused by revolution/war, sanctions, sale of your car, test drives, tyre damage, unattended car theft, unlawful purposes, unlicensed driving, and unregistered cars."
  },
  {
    "title": "Accidental Loss or Damage Cover",
    "text": "We cover accidental loss or damage to your car caused by an incident in the period of insurance. Examples include hail, storm, flood, fire, theft, malicious damage, and collision."
  },
  {
    "title": "Limit of Accidental Loss or Damage Cover",
    "text": "The most we will pay for any one incident is the amount covered for your car as shown on your certificate of insurance."
  },
  {
    "title": "Third Party Property Damage Cover",
    "text": "We cover you or anyone you authorise to drive your car for legal liability to pay compensation for loss or damage to another person's car or property."
  },
  {
    "title": "Limit of Third Party Property Damage Cover",
    "text": "The most we will pay for all claims from any one incident for legal liability covered by this policy is $20 million, including all associated legal costs."
  },
  {
    "title": "Additional Covers",
    "text": "When a claim for loss or damage to your car is covered, you may be entitled to additional covers, subject to the conditions of your policy and the 'Things we don't cover' section."
  },
  {
    "title": "Additional Covers",
    "text": "These are additional benefits that come with your policy, including transport cover, hire car after theft, hire car after a not-at-fault incident, and more."
  },
  {
    "title": "Transport Cover",
    "text": "We cover your transport costs if your car is damaged in an incident covered by your policy."
  },
  {
    "title": "Hire Car After Theft",
    "text": "We arrange and pay for a hire car if your car is stolen and covered by your policy."
  },
  {
    "title": "Hire Car After a Not-at-Fault Incident",
    "text": "We arrange and pay for a hire car if your car is damaged in an incident covered by your policy and you were not at fault."
  },
  {
    "title": "After Claim Expenses",
    "text": "We cover reasonable costs for emergency repairs, accommodation, and personal property damage after a covered incident."
  },
  {
    "title": "Baby Capsules and Child Seats",
    "text": "We cover the cost of replacing baby capsules and child seats stolen or damaged in a covered incident."
  },
  {
    "title": "Trailer Cover",
    "text": "We cover accidental loss or damage to your trailer caused by a covered incident."
  },
  {
    "title": "Substitute Car",
    "text": "We cover you for legal liability to pay compensation for loss or damage to another person's car or property while using a substitute car."
  },
  {
    "title": "Third Party Property Damage Cover for Caravans and Trailers",
    "text": "We cover you for legal liability to pay compensation for loss or damage to another person's vehicle or property caused by your caravan or trailer."
  },
  {
    "title": "Hire Car After an Event for Unlimited Days",
    "text": "We arrange and pay for a hire car if your car is damaged and cannot be safely driven, is being repaired, or has been stolen."
  },
  {
    "title": "Windscreen and Window Glass Cover",
    "text": "We cover the cost to repair or replace windscreen or window glass without an excess, with one excess-free claim per period of insurance."
  },
  {
    "title": "AAMI Roadside Assist",
    "text": "A dedicated emergency roadside assistance service for your car, providing 24-hour assistance Australia-wide for issues like flat tyres, towing, and emergency fuel delivery."
  },
  {
    "title": "AAMI Roadside Assist Limitations",
    "text": "There are limitations and exclusions to this cover, including fuel value, towing distance, and key assistance limits, and replacement battery cost is additional."
  },
  {
    "title": "Making a Claim",
    "text": "You must report an incident to us and provide assistance to help us handle your claim."
  },
  {
    "title": "What You Must Do",
    "text": "Talk to or meet with experts we choose, assist us in handling your claim, and allow us to move your car to a repair facility."
  },
  {
    "title": "What You Must Not Do",
    "text": "Do not admit liability, negotiate or settle a claim without our consent, or dispose of damaged parts without our consent."
  },
  {
    "title": "Establishing Your Loss",
    "text": "You must prove an incident took place and provide proof of ownership and value."
  },
  {
    "title": "How We Settle Your Claim",
    "text": "We will either repair or replace your car, pay you the assessed quote, or settle your claim as a total loss."
  },
  {
    "title": "AAMI Lifetime Repair Guarantee",
    "text": "The quality of workmanship and materials used in repairs is guaranteed for life."
  },
  {
    "title": "Total Loss",
    "text": "Your car becomes a total loss if it is stolen and unrecovered after 14 days or if it is uneconomical or unsafe to repair."
  },
  {
    "title": "Deductions from Your Total Loss Claim",
    "text": "We will deduct excesses, unpaid premium, and other applicable amounts from your total loss claim."
  },
  {
    "title": "Cars Under Finance",
    "text": "If a credit provider has a financial interest in your car, we will pay them what they are entitled to and pay you any balance."
  },
  {
    "title": "Our Right to Recover from Those Responsible",
    "text": "We have the right to take action or start legal proceedings against any person or entity liable for your loss."
  },
  {
    "title": "Example 1: Total Loss",
    "text": "Your car is insured for $14,000 and is damaged by hail, making it a total loss. You pay a $650 excess and $250 for unexpired registration and CTP/MAI insurance. You have 4 remaining monthly payments of $60, which become due when your car is a total loss. Total claim: $12,860"
  },
  {
    "title": "Example 2: New Car After Total Loss for Cars Less Than 2 Years Old",
    "text": "Your car is insured for $29,800 and is damaged by fire, making it a total loss. You qualify for the 'New car after a total loss for cars less than 2 years old' additional cover. We pay $31,300 to replace your car with a new one, including on-road costs. You pay a $650 excess and $250 for unexpired registration and CTP/MAI insurance. Total claim: $31,500"
  },
  {
    "title": "Example 3: Partial Loss",
    "text": "Your car is insured for $12,700 and is damaged by a tree branch during a storm. The repairs will cost $6,000 and take 9 days to complete. You pay a $1,650 excess (standard excess + AAMI Flexi-Premiums excess). We arrange for a hire car for 9 days at $50 per day. Total claim: $4,800"
  },
  {
    "title": "Example 4: Windscreen and Window Glass Optional Cover",
    "text": "Your car is insured for $35,000 and you have the 'Windscreen and window glass cover' option. Your windscreen is damaged by a stone and needs to be replaced. The replacement cost is $350 and no excess applies. Total claim: $350"
  },
  {
    "title": "Example 5: Not at Fault Incident",
    "text": "Your car is insured for $25,600 and is hit by another car while stopped at a red light. The other driver is at fault and you provide their name and address and the registration number of the at-fault vehicle. We waive your excess and arrange for a hire car for 8 days at $75 per day. Total claim: $8,100"
  },
  {
    "title": "Example 6: Third Party Property Damage",
    "text": "You are involved in an accident where your car damages another car. You are liable for the damage and the cost of repairs is $7,000. You pay a $1,050 excess (standard excess + age excess). We also pay for towing and hire car costs for the other car. Total claim: $7,010"
  },
  {
    "title": "About Your Premium",
    "text": "The amount you pay for this insurance is called the premium. Your premium includes any applicable GST, stamp duty, other government charges and any levies that apply."
  },
  {
    "title": "Paying Your Premium",
    "text": "You must pay the premium by the due date to get this insurance cover. We will tell you how much to pay and when payment is due on your certificate of insurance."
  },
  {
    "title": "Late Annual Renewal Payments",
    "text": "If you do not pay the premium due on renewal by the due date, you have no cover from the due date."
  },
  {
    "title": "Late Monthly Instalments",
    "text": "If you pay your premium by monthly instalments and a monthly instalment is overdue, we will let you know, and we can cancel your policy."
  },
  {
    "title": "Joint Policyholders",
    "text": "When you insure your car in the names of more than one person, and all of those people are named insured on your certificate of insurance, each of them is a joint policyholder and is able to request changes and otherwise deal with the policy."
  },
  {
    "title": "Conduct of Others",
    "text": "When we consider a claim under this policy, we will have regard to any prejudice suffered by you or any other person entitled to benefit under this policy in relation to that claim, caused by mental illness of, substance abuse and/or an act of violence or intimidation by, another policyholder or person entitled to benefit under this policy."
  },
  {
    "title": "How the Goods and Services Tax (GST) Affects This Insurance",
    "text": "You must tell us about the input tax credit (ITC) you are entitled to for your premium and your claim, each time you make a claim. If you do not give us this information or if you tell us an incorrect ITC, we will not pay any GST liability you incur."
  },
  {
    "title": "Cancellation by You",
    "text": "You can cancel this policy at any time. For each car cover cancelled, you will be refunded the unexpired portion of the premium attributable to that car cover (including GST if applicable), less any non-refundable government charges."
  },
  {
    "title": "Cancellation by Us",
    "text": "We can cancel your policy where the law allows us to do so. For each car cover cancelled, you will be refunded the unexpired portion of the premium attributable to that car cover (including GST if applicable), less any non-refundable government charges."
  },
  {
    "title": "What to Do if You Have a Complaint",
    "text": "We will always do our best to provide you the highest level of service but if you are not happy, here is what you can do."
  },
  {
    "title": "Let Us Know",
    "text": "If you experience a problem, are not satisfied with our products or services or a decision we have made, let us know so that we can help. Contact us by phone: 13 22 44 or by email: aami@aami.com.au"
  },
  {
    "title": "Review by Our Customer Relations Team",
    "text": "If we are not able to resolve your complaint or you would prefer not to contact the people who provided your initial service, our Customer Relations team can assist. Contact them by phone: 1300 240 437 or by email: idr@aami.com.au"
  },
  {
    "title": "Seek Review by an External Service",
    "text": "We expect our procedures will deal fairly and promptly with your complaint. However, if you remain dissatisfied, you may be able to access the services of the Australian Financial Complaints Authority (AFCA). AFCA provides fair and independent financial services complaint resolution that is free to consumers."
  },
  {
    "title": "How to Contact AFCA",
    "text": "You can contact AFCA by phone: 1800 931 678, by email: info@afca.org.au, or in writing: Australian Financial Complaints Authority, GPO Box 3, Melbourne VIC 3001"
  },
  {
    "title": "General Insurance Code of Practice",
    "text": "We support the General Insurance Code of Practice. This code is intended to promote transparent, informed, effective and co-operative relationships between smash repairers and insurance companies based on mutual respect and open communication."
  },
  {
    "title": "Motor Vehicle Insurance and Repair Industry Code of Conduct",
    "text": "We are a signatory to and support the code."
  },
  {
    "title": "Report Insurance Fraud",
    "text": "Insurance fraud is not a victimless crime. It imposes additional costs on honest policyholders and wastes the valuable resources of our community. We actively pursue fraudulent and inflated claims in order to keep your premiums as low as possible."
  },
  {
    "title": "How to Report Suspected Insurance Fraud",
    "text": "To report suspected insurance fraud call: 1300 881 725. Let's work together to reduce the impact of insurance fraud on the community."
  },
  {
    "title": "Accessories",
    "text": "See page 16."
  },
  {
    "title": "Aftermarket Part",
    "text": "Means a vehicle part that is not sourced from the vehicle's manufacturer."
  },
  {
    "title": "Amount Covered",
    "text": "When used in relation to your car, it means the maximum amount we will pay for loss or damage to your car in any one incident, unless we say otherwise in your policy."
  },
  {
    "title": "Assessed Quote",
    "text": "Means an experienced motor vehicle assessor we appoint assesses the quote from our preferred repairer, or if our preferred repairer cannot complete the repairs, the quote we have asked you to obtain from your own repairer, to make sure it meets industry standards."
  },
  {
    "title": "Car",
    "text": "See page 16."
  },
  {
    "title": "Car Insurance Additional Information Guide",
    "text": "See page 7."
  },
  {
    "title": "Certificate of Insurance",
    "text": "Means the latest certificate of insurance, including the insurance account, we have given you. It is an important document as it shows the covers you have chosen and other policy details such as the premium that applies."
  },
  {
    "title": "Excess",
    "text": "See page 12."
  },
  {
    "title": "Family",
    "text": "Means any of the following people if they normally live with you: spouse, partner or de facto; parents (including legal guardians), parents-in-law, grandparents; children, grandchildren, brothers and sisters, including their respective spouses, partner or de-facto."
  },
  {
    "title": "Incident or Event",
    "text": "Is a single event, accident or occurrence which you did not intend or expect to happen and that is not excluded by your policy."
  },
  {
    "title": "Limit",
    "text": "The most you can claim for any one incident. It includes or excludes GST depending on your Input Tax Credit entitlement."
  },
  {
    "title": "Listed Driver",
    "text": "The person or people shown on your certificate of insurance as listed drivers."
  },
  {
    "title": "Loss or Damage",
    "text": "Loss means physical loss and damage means physical damage, unless stated otherwise in your policy."
  },
  {
    "title": "Market Value",
    "text": "The amount that the market would pay for the car (or hire car). The market value of the car (or hire car) includes many factors such as age, make, model, kilometres travelled and general condition of the car (or hire car)."
  },
  {
    "title": "Modifications",
    "text": "See page 16."
  },
  {
    "title": "Period of Insurance",
    "text": "Means when your policy starts to when it ends. It is shown on your certificate of insurance."
  },
  {
    "title": "Policy",
    "text": "Means your insurance contract. It consists of this PDS and any SPDS we have given you and your latest certificate of insurance."
  },
  {
    "title": "Private Use",
    "text": "Means your car is not used in connection with earning any income. Travel to and from your place of work is private use."
  },
  {
    "title": "Total Loss",
    "text": "See page 51."
  },
  {
    "title": "Unattended",
    "text": "Means you are not capable of keeping your car under observation or observe an attempt to interfere with it."
  },
  {
    "title": "We, Us, Our and AAMI",
    "text": "Means AAI Limited ABN 48 005 297 807, trading as AAMI."
  },
  {
    "title": "You, Your",
    "text": "The person or people shown as the insured on your certificate of insurance."
  }
]
model = SentenceTransformer('all-MiniLM-L6-v2')

texts = [chunk['text'] for chunk in data_chunks]
embeddings = model.encode(texts, convert_to_tensor=False, normalize_embeddings=True)

print("Embedding vector for first chunk:", embeddings[0])
print("Vector length:", len(embeddings[0]))

embedding_dim = embeddings[0].shape[0]
index = faiss.IndexFlatIP(embedding_dim)
index.add(np.array(embeddings).astype('float32'))

def retrieve(question, top_k=2):
    query_embedding = model.encode([question], normalize_embeddings=True)
    query_embedding = np.array(query_embedding).astype('float32')
    scores, indices = index.search(query_embedding, top_k)
    return [data_chunks[i] for i in indices[0]]

question = "What happens if my car is stolen?"
results = retrieve(question)

# Embed all text chunks
texts = [chunk['text'] for chunk in data_chunks]
embeddings = model.encode(texts, convert_to_tensor=False, normalize_embeddings=True)

# Create FAISS index
embedding_dim = embeddings[0].shape[0]
index = faiss.IndexFlatIP(embedding_dim)
index.add(np.array(embeddings).astype('float32'))

# ✅ This is your retrieval function
def retrieve_relevant_chunks(question, top_k=3):
    # Embed the question
    question_embedding = model.encode([question], normalize_embeddings=True)
    question_embedding = np.array(question_embedding).astype('float32')

    # Search FAISS index
    scores, indices = index.search(question_embedding, top_k)

    # Return top chunks
    results = [data_chunks[i] for i in indices[0]]
    return results


from retriever import retrieve_relevant_chunks

user_question = "Does the policy cover if my windscreen breaks?"
top_chunks = retrieve_relevant_chunks(user_question, top_k=2)

for chunk in top_chunks:
    print(f"\nTitle: {chunk['title']}\nText: {chunk['text']}")