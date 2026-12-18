# -*- coding: utf-8 -*-
"""Privacy Policy and Terms & Conditions for nadinecollins.com.
Fill in the four settings below, then run `python3 build.py`.
Have the final text reviewed by Dr. Nadine (and ideally a lawyer) before launch."""

BUSINESS_NAME = "Dr. Nadine Collins"            # legal business name, e.g. "Nadine Collins Ministries LLC"
MAILING_ADDRESS = "[Business mailing address]"  # required in emails and for A2P registration
GOVERNING_LAW = "the State of [State], United States"
EFFECTIVE_DATE = "December 18, 2026"


def privacy(email, phone):
    B = BUSINESS_NAME
    return f"""
<p class="legal-meta">Effective date: {EFFECTIVE_DATE}</p>
<p>This Privacy Policy explains how {B} ("we", "us", "our") collects, uses and protects your personal information when you visit <strong>nadinecollins.com</strong>, our booking and registration pages at <strong>go.nadinecollins.com</strong>, our student portal at <strong>learn.nadinecollins.com</strong>, or communicate with us by email, phone or text message (together, the "Services").</p>

<h2 id="collect">1. Information we collect</h2>
<p><strong>Information you give us.</strong> When you fill in a form, download a free resource, register for an event, book a call, buy a program or contact us, we may collect your name, email address, phone number, country, organization, role, event details, messages you send us and any other details you choose to share (for example, a prayer request).</p>
<p><strong>Payment information.</strong> Payments are processed securely by our payment processor, Stripe. We do not see or store your full card number. We receive limited details such as your name, email, the amount paid and the last four digits of your card.</p>
<p><strong>Course and account information.</strong> If you enroll in a program, we keep your login details, the courses you have access to, your progress and completion records, quiz answers and posts you make in our online community.</p>
<p><strong>Information collected automatically.</strong> Like most websites, we and our service providers collect technical information such as your IP address, browser, device, pages visited and how you arrived at our site, using cookies and similar technologies.</p>

<h2 id="use">2. How we use your information</h2>
<ul>
  <li>To deliver what you asked for: free resources, event access, bookings, courses and certificates.</li>
  <li>To process payments and send receipts.</li>
  <li>To respond to your questions, speaking inquiries and partnership requests.</li>
  <li>To send emails such as our weekly prayer stories, the WOW Life magazine, program information and event invitations (you can unsubscribe at any time).</li>
  <li>To send text messages if you have given your consent (see Section 4).</li>
  <li>To improve our website, programs and communications.</li>
  <li>To protect our Services, prevent fraud and meet legal obligations.</li>
</ul>

<h2 id="share">3. How we share your information</h2>
<p><strong>We do not sell or rent your personal information.</strong> We share it only with trusted service providers who help us run the Services, and only as needed for them to do so, including:</p>
<ul>
  <li>HighLevel (LeadConnector): our customer management, email, text messaging, booking, forms and course platform.</li>
  <li>Stripe: payment processing.</li>
  <li>Zoom and Google: video meetings and calendar scheduling.</li>
  <li>Our website host and email delivery providers.</li>
</ul>
<p>We may also disclose information if required by law, to protect our rights or the safety of others, or as part of a transfer of our business.</p>

<h2 id="sms">4. Text messages (SMS)</h2>
<p>If you provide your mobile number and tick the consent box on one of our forms, you agree to receive text messages from {B} about bookings, event reminders, programs and offers. Message frequency varies. Message and data rates may apply. Reply <strong>STOP</strong> to opt out at any time and <strong>HELP</strong> for help. Consent is not a condition of any purchase.</p>
<p><strong>No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</strong> Text messaging opt-in data and consent are not shared with any third parties. Information may be shared only with service providers that help us deliver our text messages (such as our messaging platform and carriers).</p>

<h2 id="email">5. Email communications</h2>
<p>You can unsubscribe from our marketing emails at any time by clicking the "unsubscribe" link at the bottom of any email. We will still send you messages needed for a purchase or account you have with us, such as receipts and course access emails.</p>

<h2 id="cookies">6. Cookies</h2>
<p>We use cookies to keep our pages working, remember your preferences, measure visits and understand which content is helpful. You can block or delete cookies in your browser settings; some features may not work as intended if you do.</p>

<h2 id="keep">7. How long we keep information</h2>
<p>We keep your information for as long as you have a relationship with us and as needed to provide the Services, keep business and tax records, resolve disputes and meet legal requirements. When it is no longer needed, we delete it or make it anonymous.</p>

<h2 id="security">8. Security</h2>
<p>We use reasonable safeguards to protect your information, including secure (HTTPS) connections and trusted platforms. No method of transmission or storage is completely secure, so we cannot guarantee absolute security.</p>

<h2 id="rights">9. Your choices and rights</h2>
<p>You may ask us to access, correct or delete your personal information, or to stop using it for marketing. Depending on where you live (for example, the European Union, United Kingdom or certain U.S. states), you may have additional rights under local law. To make a request, email us at <a href="mailto:{email}">{email}</a>. We may need to verify your identity before responding.</p>

<h2 id="intl">10. International visitors</h2>
<p>We serve people in many countries. Your information may be processed in the United States and other countries where our service providers operate, which may have different data protection laws than your country.</p>

<h2 id="children">11. Children</h2>
<p>Our Services are intended for adults. We do not knowingly collect personal information from children under 13. If you believe a child has provided us information, please contact us and we will delete it.</p>

<h2 id="links">12. Other websites</h2>
<p>Our website links to other sites such as Amazon, Facebook, Instagram, YouTube and LinkedIn. Their own privacy policies apply when you visit them.</p>

<h2 id="changes">13. Changes to this policy</h2>
<p>We may update this Privacy Policy from time to time. The "Effective date" at the top shows when it was last changed.</p>

<h2 id="contact">14. Contact us</h2>
<p>{B}<br>{MAILING_ADDRESS}<br>Email: <a href="mailto:{email}">{email}</a><br>Phone: {phone}</p>
"""


def terms(email, phone):
    B = BUSINESS_NAME
    return f"""
<p class="legal-meta">Effective date: {EFFECTIVE_DATE}</p>
<p>Welcome. These Terms &amp; Conditions ("Terms") apply to your use of <strong>nadinecollins.com</strong>, <strong>go.nadinecollins.com</strong>, <strong>learn.nadinecollins.com</strong> and all programs, courses, coaching, events, downloads and other products and services offered by {B} ("we", "us", "our"). By using our website or purchasing or accessing any program, you agree to these Terms. If you do not agree, please do not use our Services.</p>

<h2 id="use">1. Use of the website</h2>
<p>You agree to use our website and Services only for lawful purposes and not to interfere with their operation, attempt to access areas you are not authorized to use, or copy, scrape or misuse our content.</p>

<h2 id="programs">2. Programs, courses and coaching</h2>
<p>Program descriptions on our website explain what each program includes. We may update lessons, materials, schedules or bonuses to improve a program. Live sessions may be rescheduled when needed; recordings are provided where stated.</p>
<p>When you enroll, you receive a personal, non-transferable license to access the program for your own use. Unless stated otherwise, you keep access to self-paced course content for as long as the program is offered on our platform.</p>

<h2 id="accounts">3. Accounts</h2>
<p>You are responsible for keeping your login details private and for activity under your account. Do not share your login. We may suspend access if an account is shared or misused.</p>

<h2 id="payments">4. Payments and payment plans</h2>
<p>Prices are shown in U.S. dollars unless stated otherwise. Payments are processed securely by Stripe. If you choose a payment plan, you authorize us to charge your payment method on each scheduled date until the full price is paid. If a payment fails, we may pause access until the balance is paid. Choosing a payment plan is a commitment to pay the full program price.</p>

<h2 id="refunds">5. Refunds</h2>
<p>Because our programs give immediate access to digital content, all purchases are final and non-refundable once access has been granted, unless a specific program states its own refund guarantee on its sales page or a refund is required by law. If you have a concern about a purchase, please contact us at <a href="mailto:{email}">{email}</a> within 7 days and we will do our best to help.</p>

<h2 id="events">6. Events and bookings</h2>
<p>Free events, masterclasses and calls may be changed or rescheduled. For paid sessions, please reschedule at least 24 hours in advance using the link in your confirmation email. Missed paid sessions without notice may not be rescheduled. Speaking engagements are confirmed only by a separate written agreement, which sets out the fee, travel and cancellation terms.</p>

<h2 id="ip">7. Intellectual property</h2>
<p>All content on our website and in our programs, including videos, audio, text, worksheets, the WOW Life magazine, books, logos and the names "WOW Life", "WOW Prayer" and "Mentally Constructed Glass Ceiling&trade;", belongs to {B} or its licensors and is protected by copyright and trademark laws. You may not copy, share, resell, record, publish or create derivative works from our content without our written permission. You may print worksheets for your own personal use.</p>

<h2 id="certification">8. Certification</h2>
<p>The Certified Prayer Counselor certificate recognizes completion of our training program. It is a ministry and personal development credential; it is not a government license or a professional mental health, counseling or medical qualification.</p>

<h2 id="community">9. Community guidelines</h2>
<p>In our online community, live sessions and comments, please be respectful and kind. Do not post anything unlawful, hateful, harassing or promotional without permission. Do not share other members' personal stories outside the community. We may remove content or members who do not follow these guidelines.</p>

<h2 id="disclaimer">10. Disclaimer</h2>
<p>Our programs, books and content are for spiritual, educational and personal development purposes. They are not a substitute for professional medical, psychological, legal or financial advice. Testimonials reflect individual experiences; results vary and are not guaranteed, and depend on your own effort and circumstances.</p>

<h2 id="liability">11. Limitation of liability</h2>
<p>To the fullest extent allowed by law, {B} is not liable for any indirect, incidental or consequential damages arising from your use of the Services. Our total liability for any claim related to a purchase is limited to the amount you paid for that program or service.</p>

<h2 id="sms">12. Text messaging terms</h2>
<p>By opting in to text messages, you agree to receive recurring messages from {B} about bookings, event reminders, programs and offers. Message frequency varies. Message and data rates may apply. Reply <strong>STOP</strong> to cancel at any time; you will receive one final message confirming you have been unsubscribed. Reply <strong>HELP</strong> for help, or contact us at <a href="mailto:{email}">{email}</a> or {phone}. Carriers are not liable for delayed or undelivered messages. Consent is not a condition of purchase. See our <a href="privacy.html">Privacy Policy</a> for how we handle your information.</p>

<h2 id="third">13. Third-party links and services</h2>
<p>Our website links to third-party sites and services (for example Amazon, Zoom, Stripe and social media). We are not responsible for their content or practices.</p>

<h2 id="law">14. Governing law</h2>
<p>These Terms are governed by the laws of {GOVERNING_LAW}, without regard to conflict of law rules.</p>

<h2 id="changes">15. Changes to these Terms</h2>
<p>We may update these Terms from time to time. The "Effective date" above shows when they were last changed. Continued use of the Services after changes means you accept the updated Terms.</p>

<h2 id="contact">16. Contact us</h2>
<p>{B}<br>{MAILING_ADDRESS}<br>Email: <a href="mailto:{email}">{email}</a><br>Phone: {phone}</p>
"""
