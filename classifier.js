// Enquiry classifier, rules based, no API key needed.
// This file is the source of the rules engine inside the n8n workflow.
// The workflow embeds a copy of this logic in its Classify Enquiry node.
//
// AI SLOT: when a Gemini key is available, replace this rules block with an
// AI Classifier node (Gemini) in the workflow. The output shape below must
// stay the same: score, verdict, reasons, ownerAlert, autoReply.
// Until then the rules below do the filtering, and they work with zero keys.

function classify(input) {
  const message = String((input && input.message) || '').trim();
  const sender = (input && input.sender) || 'Unknown';
  const channel = (input && input.channel) || 'WhatsApp';
  const vendor = (input && input.vendor) || 'general';
  const text = message.toLowerCase();

  const signals = [];
  let score = 0;
  const has = (...words) => words.some((w) => text.includes(w));

  // Ready to pay, or asking how to pay, or offering a deposit.
  if (has('i can pay now', 'i will pay now', 'send account', 'send your account', 'send acct', 'how do i pay', 'i want to pay', 'deposit', 'i have paid', 'i just paid', 'transfer now', 'i am ready to pay', 'ready to pay', 'take my money', 'send your acct')) {
    score += 3;
    signals.push('ready to pay or deposit');
  }

  // A budget or an amount, named in the message.
  if (/\b(budget|my budget is|i have|i can afford)\b/.test(text) && /\d/.test(text)) {
    score += 2;
    signals.push('budget mentioned');
  } else if (/\b\d{2,3}k\b/.test(text) || /\b\d{5,}\b/.test(text)) {
    score += 1;
    signals.push('amount mentioned');
  }

  // Urgency, a date or a deadline.
  if (has('today', 'tomorrow', 'urgent', 'asap', 'need it for', 'this weekend', 'on saturday', 'on friday', 'this week', 'before friday', 'this evening')) {
    score += 2;
    signals.push('urgent timing');
  }

  // Delivery location given.
  if (has('lekki', 'ikeja', 'yaba', 'surulere', 'abuja', 'port harcourt', 'ibadan', 'deliver to', 'my address', 'my location', 'deliver')) {
    score += 1;
    signals.push('delivery location given');
  }

  // A specific product, named with detail, not just a category.
  const productWords = {
    hair: ['inch', 'bone straight', 'frontal', 'closure', 'bundles', 'wig', 'hd lace', 'dd', 'sdd'],
    skincare: ['serum', 'ml', 'cream', 'spf', 'toner', 'cleanser', 'vitamin c', 'niacinamide'],
    fashion: ['size', 'uk ', 'dress', 'sneakers', 'two piece', 'abaya', 'gown', 'set'],
    gadgets: ['gb', 'iphone', 'samsung', 'watts', 'mah', 'airpods', 'ps5', 'laptop', '128gb', '256gb'],
  };
  const words = productWords[vendor] || [];
  const productNamed = words.some((w) => text.includes(w));
  if (productNamed) {
    score += 2;
    signals.push('specific product named');
  }

  // Only asking how much, with nothing else. A price plus a product is not this.
  const priceOnly = /^(how much|price|how much is it|how much is this|price\?|hw much|how much is the price)/.test(text) && !productNamed && score <= 0;
  if (priceOnly) {
    score -= 2;
    signals.push('only asking how much');
  }

  // Haggling on price.
  if (has('last price', 'can you reduce', 'reduce it', 'too expensive', 'too costly', 'my friend sells', 'cheaper', 'what is your last', 'how much last', 'give me discount', 'too much')) {
    score -= 2;
    signals.push('haggling on price');
  }

  // Stalling, will think about it.
  if (has('i will get back to you', 'let me think', 'i will think about it', 'i will let you know', 'not now', 'maybe later')) {
    score -= 1;
    signals.push('stalling');
  }

  // Greeting only, nothing else.
  if (/^(hi|hello|hey|good morning|good afternoon|good evening)\.?$/.test(text)) {
    score -= 2;
    signals.push('greeting only');
  }

  const verdict = score >= 4 ? 'buyer' : 'time waster';

  let ownerAlert = '';
  let autoReply = '';
  if (verdict === 'buyer') {
    ownerAlert = 'Real buyer: ' + sender + ' on ' + channel + '. ' + vendor + ' enquiry, score ' + score + '. They said: ' + message + ' Reply with payment details and confirm delivery.';
    autoReply = 'Thanks ' + sender + ', we have your order details. We are sending payment details now. Please pay and share the receipt so we confirm your order straight away.';
  } else {
    ownerAlert = '';
    autoReply = 'Thanks for asking. Here is our price list and delivery info. When you are ready to order, send the item name and your delivery address and we will take it from there.';
  }

  return {
    sender,
    channel,
    vendor,
    message,
    score,
    verdict,
    reasons: signals,
    ownerAlert,
    autoReply,
    receivedAt: new Date().toISOString(),
  };
}

module.exports = { classify };
