(() => {
  const DEFAULT_AVATAR =
    'data:image/svg+xml;charset=UTF-8,' +
    encodeURIComponent(
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 112">' +
      '<rect width="100" height="112" fill="#e9eef5"/>' +
      '<circle cx="50" cy="40" r="20" fill="#7c8ea6"/>' +
      '<path d="M16 104c4-22 20-34 34-34s30 12 34 34" fill="#7c8ea6"/>' +
      '</svg>'
    );

  const I18N = {
    en: {
      skip: 'Skip to Main Content',
      utility_title: 'Citizen Welfare Portal  |  भारत नागरिक कल्याण पोर्टल',
      contrast: 'Contrast',
      brand_subtitle: 'Integrated Central & State Government Scheme Discovery Portal',
      helpline_label: 'National Citizen Help',
      ai_desk: 'AI Welfare Desk',
      ai_online: 'Online • 24×7',
      nav_home: 'Home',
      nav_profile: 'Applicant Profile & e-Card',
      nav_eligibility: 'Eligibility Finder',
      nav_report: 'My Scheme Report',
      nav_documents: 'Document Checklist',
      nav_assistant: 'Ask Sahayak (AI)',
      nav_helpdesk: 'Helpdesk & FAQs',
      hero_eyebrow: 'UNIFIED WELFARE DISCOVERY • आपका हक, आपके द्वार',
      hero_title: 'Find Central & State Government Schemes Tailored to Your Family',
      hero_desc: 'Enter your household profile once and receive a structured advisory report covering direct cash transfers, subsidies, pensions, scholarships, healthcare coverage, required documents, official portals, and weekly action steps.',
      cta_start: 'Start Eligibility Check →',
      cta_card: 'Generate e-Sahayak Card',
      cta_ask: 'Ask Sahayak AI',
      try_demo: 'Try instant demo profile:',
      quick_tag: 'QUICK START',
      quick_title: 'Check Your Entitlements',
      label_state: 'Select State / UT',
      label_age: 'Age',
      label_gender: 'Gender',
      label_income: 'Annual Family Income (₹)',
      qs_submit: 'Continue to Full Assessment →',
      qs_note: 'No registration or API key required. Instant & free.',
      stat_states: 'States & Union Territories Covered',
      stat_schemes: 'Unified Welfare & Subsidy Matching',
      stat_card: 'Downloadable Digital Benefits Card',
      stat_ai: 'AI Advisory in English & हिन्दी',
      cat_heading: 'Browse by Citizen Category',
      cat_sub: 'Select a welfare category to pre-fill the Eligibility Finder with relevant needs.',
      view_full_form: 'Open Full Eligibility Form',
      how_heading: 'How Sahayak Portal Works',
      how_sub: 'Three simple steps to discover every scheme and subsidy your family is eligible to receive.',
      step1_title: 'Create Profile & e-Sahayak Card',
      step1_desc: 'Add applicant credentials, government ID type, and optional photo to generate your printable Digital Benefits Pass.',
      step2_title: 'Complete Household Assessment',
      step2_desc: 'Fill age, state, ration card, income, employment, farmer/MSME details, and priority daily life needs in our guided wizard.',
      step3_title: 'Receive Official-Style Action Plan',
      step3_desc: 'Get matched schemes, estimated annual benefit value, required document checklist, verified portal links, and AI Q&A support.',
      portals_heading: 'Key National Digital Public Services',
      profile_heading: 'Applicant Identity & Digital Benefits Card',
      profile_sub: 'Enter applicant credentials below to generate your printable e-Sahayak Benefits Pass. All photo processing stays locally inside your browser.',
      cred_title: 'Applicant Credentials',
      elig_heading: 'Scheme Eligibility Assessment Form',
      elig_sub: 'Complete the 5 short sections below. Sahayak AI matches your household against Central & State welfare schemes automatically.',
      report_heading: 'Personalized Government Scheme Advisory Report',
      report_sub: 'Detailed Central & State entitlements matched to your profile, with documents, helplines, and official portal links.',
      docs_heading: 'Consolidated Document Readiness Checklist',
      docs_sub: 'Track every certificate and proof required across your matched schemes before visiting a CSC or applying online.',
      assistant_heading: 'Ask Sahayak — 24×7 Citizen Welfare Assistant',
      assistant_sub: 'Ask follow-up questions in English, Hindi, or Hinglish about application steps, required documents, deadlines, or CSC charges.',
      helpdesk_heading: 'Toll-Free Helplines & Frequently Asked Questions',
      helpdesk_sub: 'Verified national citizen helpline directory and guidance on safe government scheme applications.'
    },
    hi: {
      skip: 'मुख्य सामग्री पर जाएं',
      utility_title: 'नागरिक कल्याण पोर्टल  |  Citizen Welfare Portal',
      contrast: 'कंट्रास्ट',
      brand_subtitle: 'एकीकृत केंद्र एवं राज्य सरकारी योजना खोज पोर्टल',
      helpline_label: 'राष्ट्रीय नागरिक सहायता',
      ai_desk: 'AI कल्याण डेस्क',
      ai_online: 'ऑनलाइन • 24×7',
      nav_home: 'मुख्य पृष्ठ',
      nav_profile: 'आवेदक प्रोफ़ाइल व ई-कार्ड',
      nav_eligibility: 'पात्रता जांच',
      nav_report: 'मेरी योजना रिपोर्ट',
      nav_documents: 'दस्तावेज़ सूची',
      nav_assistant: 'सहायक से पूछें (AI)',
      nav_helpdesk: 'हेल्पडेस्क व FAQ',
      hero_eyebrow: 'एकीकृत कल्याण खोज • आपका हक, आपके द्वार',
      hero_title: 'अपने परिवार के लिए केंद्र और राज्य सरकार की सभी योजनाएं खोजें',
      hero_desc: 'एक बार अपने परिवार की जानकारी भरें और पाएं सीधी नकद सहायता, सब्सिडी, पेंशन, छात्रवृत्ति, स्वास्थ्य बीमा, ज़रूरी दस्तावेज़ और आधिकारिक पोर्टल लिंक।',
      cta_start: 'पात्रता जांच शुरू करें →',
      cta_card: 'ई-सहायक कार्ड बनाएं',
      cta_ask: 'सहायक AI से पूछें',
      try_demo: 'डेमो प्रोफ़ाइल आज़माएं:',
      quick_tag: 'त्वरित शुरुआत',
      quick_title: 'अपनी पात्रता जांचें',
      label_state: 'राज्य / केंद्र शासित प्रदेश चुनें',
      label_age: 'आयु',
      label_gender: 'लिंग',
      label_income: 'वार्षिक पारिवारिक आय (₹)',
      qs_submit: 'पूर्ण फॉर्म पर आगे बढ़ें →',
      qs_note: 'कोई रजिस्ट्रेशन या API कुंजी आवश्यक नहीं। निःशुल्क।',
      stat_states: 'राज्य एवं केंद्र शासित प्रदेश',
      stat_schemes: 'केंद्र व राज्य योजना मिलान',
      stat_card: 'डाउनलोड करने योग्य डिजिटल कार्ड',
      stat_ai: 'अंग्रेज़ी व हिन्दी में AI सहायता',
      cat_heading: 'नागरिक श्रेणी के अनुसार देखें',
      cat_sub: 'संबंधित आवश्यकताओं के साथ पात्रता फॉर्म भरने के लिए श्रेणी चुनें।',
      view_full_form: 'पूरा पात्रता फॉर्म खोलें',
      how_heading: 'सहायक पोर्टल कैसे काम करता है',
      how_sub: 'अपने परिवार की सरकारी योजनाएं जानने के लिए 3 आसान कदम।',
      step1_title: 'प्रोफ़ाइल व ई-सहायक कार्ड बनाएं',
      step1_desc: 'अपना नाम, पहचान पत्र और फोटो जोड़कर डिजिटल बेनिफिट पास तैयार करें।',
      step2_title: 'परिवार की पात्रता जानकारी भरें',
      step2_desc: 'उम्र, राज्य, राशन कार्ड, आय, रोजगार और दैनिक आवश्यकताएं दर्ज करें।',
      step3_title: 'योजना रिपोर्ट व कार्य योजना पाएं',
      step3_desc: 'मिलान की गई योजनाएं, वार्षिक लाभ अनुमान, दस्तावेज़ सूची और AI मार्गदर्शन प्राप्त करें।',
      portals_heading: 'प्रमुख राष्ट्रीय डिजिटल सेवाएं',
      profile_heading: 'आवेदक पहचान एवं डिजिटल बेनिफिट कार्ड',
      profile_sub: 'अपना प्रिंटेबल ई-सहायक पास बनाने के लिए नीचे जानकारी भरें। फोटो आपके ब्राउज़र में सुरक्षित रहती है।',
      cred_title: 'आवेदक विवरण',
      elig_heading: 'योजना पात्रता मूल्यांकन फॉर्म',
      elig_sub: 'नीचे दिए गए 5 सरल चरण पूरे करें। सहायक AI आपके लिए सभी योग्य योजनाएं खोजेगा।',
      report_heading: 'व्यक्तिगत सरकारी योजना सलाह रिपोर्ट',
      report_sub: 'आपकी प्रोफ़ाइल के अनुसार केंद्र व राज्य योजनाएं, दस्तावेज़, हेल्पलाइन व आधिकारिक पोर्टल लिंक।',
      docs_heading: 'समेकित दस्तावेज़ तैयारी सूची',
      docs_sub: 'ऑनलाइन आवेदन या CSC केंद्र जाने से पहले आवश्यक प्रमाण-पत्रों की जांच करें।',
      assistant_heading: 'सहायक से पूछें — 24×7 नागरिक सहायता',
      assistant_sub: 'आवेदन प्रक्रिया, दस्तावेज़, अंतिम तिथि या CSC शुल्क के बारे में हिन्दी या अंग्रेज़ी में पूछें।',
      helpdesk_heading: 'टोल-फ्री हेल्पलाइन एवं सामान्य प्रश्न',
      helpdesk_sub: 'सत्यापित राष्ट्रीय हेल्पलाइन नंबर और सुरक्षित आवेदन संबंधी मार्गदर्शन।'
    }
  };

  const CAT_ICONS = {
    agriculture: '<path d="M12 22V12M12 12C12 7 7 4 3 4c0 4 3 8 9 8zm0 0c0-5 5-8 9-8 0 4-3 8-9 8z"/>',
    education: '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>',
    health: '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
    women: '<circle cx="12" cy="8" r="5"/><path d="M12 13v8M9 18h6"/>',
    housing: '<path d="M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
    business: '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/>',
    skills: '<circle cx="12" cy="12" r="9"/><path d="M9 12l2 2 4-4"/>',
    pension: '<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>'
  };

  const state = {
    config: null,
    language: 'en',
    fontScale: 1,
    currentStep: 0,
    photoDataUrl: DEFAULT_AVATAR,
    activeReport: null,
    activeProfile: null,
    reportFilter: 'all',
    reportSearch: '',
    savedSchemes: JSON.parse(localStorage.getItem('sahayak_saved_schemes') || '[]'),
    checkedActions: JSON.parse(localStorage.getItem('sahayak_checked_actions') || '{}'),
    checkedDocs: JSON.parse(localStorage.getItem('sahayak_checked_docs') || '{}'),
    chatHistory: []
  };

  const $ = (id) => document.getElementById(id);

  function esc(str) {
    return String(str ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function safeUrl(url) {
    const s = String(url || '').trim();
    if (/^https?:\/\//i.test(s)) return s;
    if (s && !s.includes(':')) return `https://${s}`;
    return 'https://www.myscheme.gov.in';
  }

  function formatINR(num) {
    const n = Number(num || 0);
    if (!Number.isFinite(n)) return '₹0';
    return '₹' + Math.round(n).toLocaleString('en-IN');
  }

  function toast(msg, type = 'info') {
    const wrap = $('toast-container');
    const el = document.createElement('div');
    el.className = `toast ${type}`;
    el.textContent = msg;
    wrap.appendChild(el);
    setTimeout(() => {
      el.style.opacity = '0';
      el.style.transition = 'opacity 0.25s';
      setTimeout(() => el.remove(), 260);
    }, 3400);
  }

  function navigateTo(viewId) {
    document.querySelectorAll('.view').forEach((v) => v.classList.remove('active'));
    document.querySelectorAll('.nav-item').forEach((b) => b.classList.remove('active'));
    const target = $(`view-${viewId}`);
    if (target) target.classList.add('active');
    const navBtn = document.querySelector(`.nav-item[data-view="${viewId}"]`);
    if (navBtn) navBtn.classList.add('active');
    $('nav-list').classList.remove('open');
    $('mobile-menu-btn').setAttribute('aria-expanded', 'false');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function setWizardStep(step) {
    const clamped = Math.max(0, Math.min(4, step));
    state.currentStep = clamped;
    document.querySelectorAll('.wizard-pane').forEach((p, idx) => {
      p.classList.toggle('active', idx === clamped);
    });
    document.querySelectorAll('.wstep').forEach((b, idx) => {
      b.classList.toggle('active', idx === clamped);
      b.classList.toggle('done', idx < clamped);
      b.setAttribute('aria-selected', idx === clamped ? 'true' : 'false');
    });
    $('btn-prev-step').style.visibility = clamped === 0 ? 'hidden' : 'visible';
    $('btn-next-step').style.display = clamped === 4 ? 'none' : 'inline-flex';
    $('btn-submit-elig').style.display = clamped === 4 ? 'inline-flex' : 'none';
  }

  function applyLanguage(lang) {
    state.language = lang;
    document.documentElement.lang = lang;
    document.querySelectorAll('.lang-btn').forEach((b) => {
      b.classList.toggle('active', b.dataset.lang === lang);
    });
    const dict = I18N[lang] || I18N.en;
    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.dataset.i18n;
      if (dict[key]) el.textContent = dict[key];
    });
  }

  function updateConditionalFields() {
    $('box-studying').hidden = $('f-studying').value !== 'Yes';
    const emp = $('f-employment').value;
    $('box-farmer').hidden = emp !== 'Farmer';
    $('box-msme').hidden = emp !== 'MSME owner';
    $('group-children-ages').hidden = Number($('f-children-count').value || 0) <= 0;
    $('group-senior-age').hidden = $('f-senior').value !== 'Yes';
    $('income-formatted').textContent = `${formatINR($('f-income').value)} / year`;
  }

  function generateBarcodeSVG(seedStr) {
    const svg = $('card-barcode');
    let hash = 2166136261;
    for (let i = 0; i < seedStr.length; i++) {
      hash ^= seedStr.charCodeAt(i);
      hash = Math.imul(hash, 16777619);
    }
    let x = 2;
    const bars = [];
    while (x < 116) {
      hash = Math.imul(hash ^ (hash >>> 15), 2246822507);
      const w = 1 + (Math.abs(hash) % 3);
      const gap = 1 + (Math.abs(hash >>> 4) % 2);
      bars.push(`<rect x="${x}" y="0" width="${w}" height="28" fill="#ffffff"/>`);
      x += w + gap;
    }
    svg.innerHTML = bars.join('');
  }

  function updateDigitalCard() {
    const name = $('inp-name').value.trim();
    const mobile = $('inp-mobile').value.trim();
    const email = $('inp-email').value.trim();
    const idType = $('inp-id-type').value;
    const idVal = $('inp-id-val').value.trim();
    const st = $('f-state').value || 'Uttar Pradesh';

    $('card-name').textContent = name ? name.toUpperCase() : 'APPLICANT NAME';
    $('card-id-label').textContent = `GOVT ID (${idType})`;
    $('card-id-val').textContent = idVal || 'XXXX-XXXX-XXXX';
    $('card-mobile').textContent = mobile || '9876XXXXXX';
    $('card-email').textContent = email || 'not@provided.com';
    $('card-state').textContent = st;
    $('card-photo').src = state.photoDataUrl || DEFAULT_AVATAR;

    const tail = mobile.replace(/\D/g, '').slice(-4) || '0000';
    const sig = `SHY-IN-${tail}`;
    $('card-sig').textContent = sig;
    generateBarcodeSVG(`${name}|${idVal}|${mobile}|${st}`);
  }

  function downloadCardPNG() {
    const canvas = document.createElement('canvas');
    const W = 940;
    const H = 560;
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext('2d');

    const grad = ctx.createLinearGradient(0, 0, W, H);
    grad.addColorStop(0, '#0b2545');
    grad.addColorStop(0.55, '#123e73');
    grad.addColorStop(1, '#0a2f5c');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    ctx.fillStyle = '#ff671f';
    ctx.fillRect(0, 0, W / 3, 12);
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(W / 3, 0, W / 3, 12);
    ctx.fillStyle = '#046a38';
    ctx.fillRect((W / 3) * 2, 0, W / 3, 12);

    ctx.fillStyle = 'rgba(255,255,255,0.05)';
    ctx.fillRect(0, 12, W, 94);
    ctx.strokeStyle = 'rgba(255,255,255,0.18)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, 106);
    ctx.lineTo(W, 106);
    ctx.stroke();

    ctx.fillStyle = '#ffb067';
    ctx.font = 'bold 34px "Noto Sans", sans-serif';
    ctx.fillText('SAHAYAK  •  सहायक', 44, 58);
    ctx.fillStyle = '#b7e6cc';
    ctx.font = 'bold 16px "Noto Sans", sans-serif';
    ctx.fillText('CITIZEN DIGITAL BENEFITS PASS', 44, 86);

    ctx.fillStyle = '#046a38';
    ctx.fillRect(W - 220, 38, 176, 38);
    ctx.fillStyle = '#ffffff';
    ctx.font = 'bold 16px "Noto Sans", sans-serif';
    ctx.fillText('ACTIVE PROFILE', W - 196, 63);

    const drawDetails = () => {
      const name = ($('inp-name').value.trim() || 'APPLICANT NAME').toUpperCase();
      const idType = $('inp-id-type').value;
      const idVal = $('inp-id-val').value.trim() || 'XXXX-XXXX-XXXX';
      const mobile = $('inp-mobile').value.trim() || '9876XXXXXX';
      const email = $('inp-email').value.trim() || 'not@provided.com';
      const st = $('f-state').value || 'Uttar Pradesh';
      const sig = $('card-sig').textContent;

      ctx.fillStyle = 'rgba(255,255,255,0.68)';
      ctx.font = 'bold 15px "Noto Sans", sans-serif';
      ctx.fillText('FULL NAME', 274, 172);
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 34px "Noto Sans", sans-serif';
      ctx.fillText(name.slice(0, 26), 274, 212);

      ctx.fillStyle = 'rgba(255,255,255,0.68)';
      ctx.font = 'bold 15px "Noto Sans", sans-serif';
      ctx.fillText(`GOVT ID (${idType.toUpperCase()})`, 274, 256);
      ctx.fillStyle = '#ffe3c2';
      ctx.font = 'bold 28px "Courier New", monospace';
      ctx.fillText(idVal.slice(0, 24), 274, 290);

      ctx.fillStyle = 'rgba(255,255,255,0.68)';
      ctx.font = 'bold 14px "Noto Sans", sans-serif';
      ctx.fillText('MOBILE', 274, 338);
      ctx.fillText('STATE / UT', 560, 338);
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 22px "Noto Sans", sans-serif';
      ctx.fillText(mobile, 274, 368);
      ctx.fillText(st.slice(0, 22), 560, 368);

      ctx.fillStyle = 'rgba(255,255,255,0.68)';
      ctx.font = 'bold 14px "Noto Sans", sans-serif';
      ctx.fillText('EMAIL', 274, 408);
      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 20px "Noto Sans", sans-serif';
      ctx.fillText(email.slice(0, 38), 274, 434);

      ctx.fillStyle = 'rgba(7,25,49,0.55)';
      ctx.fillRect(0, 464, W, 96);
      ctx.fillStyle = 'rgba(255,255,255,0.65)';
      ctx.font = 'bold 13px "Noto Sans", sans-serif';
      ctx.fillText('REFERENCE SIGNATURE', 44, 498);
      ctx.fillStyle = '#ffbe76';
      ctx.font = 'bold 24px "Courier New", monospace';
      ctx.fillText(sig, 44, 530);

      let bx = W - 280;
      const seed = `${name}|${idVal}`;
      let h = 2166136261;
      for (let i = 0; i < seed.length; i++) {
        h ^= seed.charCodeAt(i);
        h = Math.imul(h, 16777619);
      }
      ctx.fillStyle = '#ffffff';
      while (bx < W - 44) {
        h = Math.imul(h ^ (h >>> 15), 2246822507);
        const bw = 2 + (Math.abs(h) % 5);
        const bg = 2 + (Math.abs(h >>> 4) % 4);
        ctx.fillRect(bx, 484, bw, 40);
        bx += bw + bg;
      }
      ctx.fillStyle = 'rgba(255,255,255,0.72)';
      ctx.font = 'bold 11px "Noto Sans", sans-serif';
      ctx.fillText('SECURE DIGITAL BENEFITS CARD', W - 246, 542);

      const safeFile = name.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '') || 'citizen';
      const link = document.createElement('a');
      link.download = `e-Sahayak_Card_${safeFile}.png`;
      link.href = canvas.toDataURL('image/png');
      link.click();
      toast('Digital Benefits Card downloaded as PNG.', 'success');
    };

    const img = new Image();
    img.onload = () => {
      ctx.fillStyle = '#f1f5f9';
      ctx.fillRect(42, 144, 192, 224);
      ctx.drawImage(img, 46, 148, 184, 216);
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 4;
      ctx.strokeRect(46, 148, 184, 216);
      ctx.fillStyle = '#e6b84c';
      ctx.fillRect(102, 386, 72, 42);
      drawDetails();
    };
    img.onerror = drawDetails;
    img.src = state.photoDataUrl || DEFAULT_AVATAR;
  }

  function getSelectedNeeds() {
    return Array.from(document.querySelectorAll('#needs-grid input[type="checkbox"]:checked')).map((el) => el.value);
  }

  function setSelectedNeeds(needs) {
    const set = new Set(needs || []);
    document.querySelectorAll('#needs-grid input[type="checkbox"]').forEach((el) => {
      el.checked = set.has(el.value);
      el.closest('.need-tile').classList.toggle('selected', el.checked);
    });
  }

  function collectProfile() {
    return {
      applier_name: $('inp-name').value.trim(),
      applier_email: $('inp-email').value.trim(),
      applier_mobile: $('inp-mobile').value.trim(),
      applier_govt_id_type: $('inp-id-type').value,
      applier_govt_id_val: $('inp-id-val').value.trim(),
      age: Number($('f-age').value || 0),
      gender: $('f-gender').value,
      category: $('f-category').value,
      religion: $('f-religion').value,
      disability: $('f-disability').value,
      marital_status: $('f-marital').value,
      state: $('f-state').value,
      district: $('f-district').value.trim(),
      area_type: $('f-area').value,
      bpl_card: $('f-bpl').value,
      ration_card: $('f-ration').value,
      income: Number($('f-income').value || 0),
      land: $('f-land').value,
      bank_account: $('f-bank').value,
      jan_dhan: $('f-jandhan').value,
      home_ownership: $('f-home').value,
      education: $('f-edu').value,
      currently_studying: $('f-studying').value,
      study_class: $('f-study-class').value.trim(),
      study_inst_type: $('f-study-inst').value,
      children_edu: $('f-children-edu').value,
      employment: $('f-employment').value,
      farmer_type: $('f-farmer-type').value,
      farmer_land: $('f-farmer-land').value.trim(),
      farmer_crops: $('f-farmer-crops').value.trim(),
      msme_reg: $('f-msme-reg').value,
      msme_turnover: Number($('f-msme-turnover').value || 0),
      family_members: Number($('f-family-members').value || 1),
      children_count: Number($('f-children-count').value || 0),
      children_ages: $('f-children-ages').value.trim(),
      pregnant_woman: $('f-pregnant').value,
      senior_citizen: $('f-senior').value,
      senior_citizen_age: Number($('f-senior-age').value || 60),
      single_parent: $('f-single-parent').value,
      needs: getSelectedNeeds(),
      language: state.language
    };
  }

  function loadPreset(presetKey, switchToElig = false) {
    const preset = state.config?.presets?.[presetKey];
    if (!preset) return;
    $('inp-name').value = preset.applier_name || '';
    $('inp-email').value = preset.applier_email || '';
    $('inp-mobile').value = preset.applier_mobile || '';
    $('inp-id-type').value = preset.applier_govt_id_type || 'Aadhaar Card';
    $('inp-id-val').value = preset.applier_govt_id_val || '';
    $('f-age').value = preset.age ?? 18;
    $('f-gender').value = preset.gender || 'Male';
    $('f-category').value = preset.category || 'General';
    $('f-religion').value = preset.religion || 'Hinduism';
    $('f-disability').value = preset.disability || 'None';
    $('f-marital').value = preset.marital_status || 'Single';
    $('f-state').value = preset.state || 'Uttar Pradesh';
    $('qs-state').value = preset.state || 'Uttar Pradesh';
    $('f-district').value = preset.district || '';
    $('f-area').value = preset.area_type || 'Rural';
    $('f-bpl').value = preset.bpl_card || 'No';
    $('f-ration').value = preset.ration_card || 'None';
    $('f-income').value = preset.income ?? 120000;
    $('f-land').value = preset.land || 'None';
    $('f-bank').value = preset.bank_account || 'Yes';
    $('f-jandhan').value = preset.jan_dhan || 'No';
    $('f-home').value = preset.home_ownership || 'Owned';
    $('f-edu').value = preset.education || 'Graduate';
    $('f-studying').value = preset.currently_studying || 'No';
    $('f-study-class').value = preset.study_class || '';
    $('f-study-inst').value = preset.study_inst_type || 'Govt';
    $('f-children-edu').value = preset.children_edu || 'Not Applicable';
    $('f-employment').value = preset.employment || 'Student';
    $('f-farmer-type').value = preset.farmer_type || 'Marginal (< 1 hectare)';
    $('f-farmer-land').value = preset.farmer_land || '';
    $('f-farmer-crops').value = preset.farmer_crops || '';
    $('f-msme-reg').value = preset.msme_reg || 'No';
    $('f-msme-turnover').value = preset.msme_turnover ?? 0;
    $('f-family-members').value = preset.family_members ?? 4;
    $('f-children-count').value = preset.children_count ?? 0;
    $('f-children-ages').value = preset.children_ages || '';
    $('f-pregnant').value = preset.pregnant_woman || 'No';
    $('f-senior').value = preset.senior_citizen || 'No';
    $('f-senior-age').value = preset.senior_citizen_age ?? 65;
    $('f-single-parent').value = preset.single_parent || 'No';
    setSelectedNeeds(preset.needs || []);
    updateConditionalFields();
    updateDigitalCard();
    updateChatContext();
    toast(`Loaded demo profile: ${preset.applier_name}`, 'success');
    if (switchToElig) {
      setWizardStep(4);
      navigateTo('eligibility');
    }
  }

  let loadingTimer = null;
  function showLoading() {
    const overlay = $('loading-overlay');
    overlay.hidden = false;
    const stages = [
      'Scanning Central Welfare Ministries & DBT schemes...',
      'Checking State-Specific schemes & subsidy slabs...',
      'Calculating estimated annual family benefit value...',
      'Compiling document checklist & weekly action plan...'
    ];
    let idx = 0;
    const mark = () => {
      $('loading-stage').textContent = stages[idx];
      for (let i = 1; i <= 4; i++) {
        const el = $(`lstep-${i}`);
        el.classList.toggle('active', i === idx + 1);
        el.classList.toggle('done', i < idx + 1);
      }
      if (idx < 3) idx++;
    };
    mark();
    loadingTimer = setInterval(mark, 2200);
  }

  function hideLoading() {
    clearInterval(loadingTimer);
    $('loading-overlay').hidden = true;
  }

  async function submitEligibility(e) {
    if (e) e.preventDefault();
    const errBox = $('elig-error');
    errBox.hidden = true;
    const profile = collectProfile();
    state.activeProfile = profile;
    updateChatContext();
    showLoading();
    try {
      const resp = await fetch('/api/find-schemes', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(profile)
      });
      const data = await resp.json();
      if (!resp.ok) {
        throw new Error(data.detail || `Server error (${resp.status})`);
      }
      state.activeReport = data;
      state.reportFilter = 'all';
      state.reportSearch = '';
      $('report-search').value = '';
      renderReport();
      renderDocumentChecklist();
      updateChatContext();
      toast('Scheme Advisory Report generated successfully!', 'success');
      navigateTo('report');
    } catch (err) {
      errBox.textContent = `Unable to generate report: ${err.message}`;
      errBox.hidden = false;
      toast(err.message, 'error');
    } finally {
      hideLoading();
    }
  }

  function toggleSaveScheme(name) {
    const idx = state.savedSchemes.indexOf(name);
    if (idx === -1) {
      state.savedSchemes.push(name);
      toast(`Saved "${name}"`, 'success');
    } else {
      state.savedSchemes.splice(idx, 1);
      toast(`Removed "${name}" from saved`, 'info');
    }
    localStorage.setItem('sahayak_saved_schemes', JSON.stringify(state.savedSchemes));
    $('saved-count').textContent = state.savedSchemes.length;
    renderReport();
  }

  function schemeCardHTML(s, isState) {
    const isSaved = state.savedSchemes.includes(s.name);
    const docs = (s.documents || []).map((d) => `<span class="doc-tag">${esc(d)}</span>`).join('');
    const telHref = (s.helpline || '').replace(/[^\d+]/g, '');
    return `
      <article class="scheme-card ${isState ? 'is-state' : ''}">
        <div class="sc-top">
          <div>
            <div class="sc-cat">${esc(s.category || (isState ? 'State Scheme' : 'Central Scheme'))}</div>
            <h4 class="sc-title">${esc(s.name)}</h4>
            <div class="sc-ministry">${esc(s.ministry)}</div>
          </div>
          <button type="button" class="save-btn ${isSaved ? 'saved' : ''}" data-save-scheme="${esc(s.name)}">
            ${isSaved ? '★ Saved' : '☆ Save'}
          </button>
        </div>
        <div class="sc-benefit">${esc(s.benefit_amount)}</div>
        <div class="sc-detail"><strong>Why you qualify:</strong> ${esc(s.why_qualify)}</div>
        <div class="sc-detail"><strong>Where to apply:</strong> ${esc(s.where_to_apply)}</div>
        ${docs ? `<div class="sc-docs">${docs}</div>` : ''}
        <div class="sc-meta-row">
          <div><span class="sc-meta-label">Deadline</span><span class="sc-meta-val">${esc(s.deadline || 'Ongoing')}</span></div>
          <div><span class="sc-meta-label">Helpline</span><span class="sc-meta-val">${telHref ? `<a href="tel:${esc(telHref)}">${esc(s.helpline)}</a>` : esc(s.helpline || '—')}</span></div>
          <div><span class="sc-meta-label">Timeline</span><span class="sc-meta-val">${esc(s.processing_time || '15–45 days')}</span></div>
        </div>
        <div class="sc-footer no-print">
          <a href="${esc(safeUrl(s.portal_url))}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Official Portal &#8599;</a>
          <button type="button" class="btn btn-outline btn-sm" data-ask-scheme="${esc(s.name)}">Ask AI How to Apply</button>
        </div>
      </article>
    `;
  }

  function renderReport() {
    if (!state.activeReport) {
      $('report-empty').hidden = false;
      $('report-content').hidden = true;
      $('nav-report-count').hidden = true;
      return;
    }

    $('report-empty').hidden = true;
    $('report-content').hidden = false;

    const { reference_id, generated_at, applicant_name, state: stName, report } = state.activeReport;
    const defList = report.definitely_qualified || [];
    const stList = report.state_specific || [];
    const mightList = report.might_qualify || [];
    const totalCount = defList.length + stList.length + mightList.length;

    $('nav-report-count').textContent = totalCount;
    $('nav-report-count').hidden = false;
    $('saved-count').textContent = state.savedSchemes.length;

    $('rep-ref-id').textContent = reference_id;
    $('rep-applicant').textContent = applicant_name || 'Citizen';
    $('rep-state').textContent = stName || report.state_name || 'India';
    $('rep-state-heading').textContent = report.state_name || stName || 'State';
    $('rep-time').textContent = generated_at;

    const sum = report.benefit_summary || {};
    $('kpi-monthly').textContent = formatINR(sum.monthly_estimate_inr);
    $('kpi-annual').textContent = formatINR(sum.annual_estimate_inr);
    $('kpi-insurance').textContent = formatINR(sum.insurance_cover_inr);
    $('kpi-count').textContent = totalCount;
    $('kpi-breakdown-sub').textContent = `${defList.length} Central • ${stList.length} State • ${mightList.length} Check`;
    $('rep-summary-note').textContent = sum.summary_text || `Total estimated direct benefit and subsidies computed for ${applicant_name || 'your household'} in ${stName}.`;

    const q = state.reportSearch.toLowerCase();
    const matchesQuery = (obj) => !q || JSON.stringify(obj).toLowerCase().includes(q);
    const f = state.reportFilter;

    const filterFn = (list) =>
      list.filter((s) => matchesQuery(s) && (f !== 'saved' || state.savedSchemes.includes(s.name)));

    const cItems = f === 'state' || f === 'might' ? [] : filterFn(defList);
    const sItems = f === 'central' || f === 'might' ? [] : filterFn(stList);
    const mItems = f === 'central' || f === 'state' ? [] : filterFn(mightList);

    $('rep-section-central').hidden = cItems.length === 0;
    $('list-central').innerHTML = cItems.map((s) => schemeCardHTML(s, false)).join('');

    $('rep-section-state').hidden = sItems.length === 0;
    $('list-state').innerHTML = sItems.map((s) => schemeCardHTML(s, true)).join('');

    $('rep-section-might').hidden = mItems.length === 0;
    $('list-might').innerHTML = mItems
      .map(
        (m) => `
      <article class="might-card">
        <div class="sc-cat">${esc(m.ministry || 'Verify Eligibility')}</div>
        <h4>${esc(m.name)}</h4>
        ${m.estimated_benefit ? `<div class="badge badge-warning">${esc(m.estimated_benefit)}</div>` : ''}
        <p><strong>Why check:</strong> ${esc(m.why_check)}</p>
        <p><strong>What to verify:</strong> ${esc(m.what_to_check)}</p>
        <div class="sc-footer no-print">
          <a href="${esc(safeUrl(m.portal_url))}" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Check Portal &#8599;</a>
        </div>
      </article>`
      )
      .join('');

    const daily = report.daily_monthly_entitlements || [];
    $('rep-section-daily').hidden = daily.length === 0;
    $('list-daily').innerHTML = daily
      .map(
        (d) => `
      <div class="ent-card">
        <div class="ent-cat">${esc(d.category || 'Benefit')}</div>
        <h4>${esc(d.title || '')}</h4>
        <p>${esc(d.detail || '')}</p>
        <div class="ent-where">Claim at: ${esc(d.where_to_claim || 'Nearest Centre')}</div>
      </div>`
      )
      .join('');

    const actions = report.urgent_actions || [];
    const renderActionProgress = () => {
      const doneCount = actions.filter((_, i) => state.checkedActions[`${reference_id}_${i}`]).length;
      $('action-progress-label').textContent = `${doneCount} / ${actions.length} Done`;
      $('action-progress-bar').style.width = actions.length ? `${Math.round((doneCount / actions.length) * 100)}%` : '0%';
    };
    $('list-actions').innerHTML = actions
      .map((a, i) => {
        const key = `${reference_id}_${i}`;
        const checked = Boolean(state.checkedActions[key]);
        return `
          <label class="action-item ${checked ? 'checked' : ''}">
            <input type="checkbox" data-action-key="${esc(key)}" ${checked ? 'checked' : ''} />
            <div>
              <strong>${i + 1}. ${esc(a.title || '')}</strong>
              <p>${esc(a.description || '')}</p>
            </div>
          </label>`;
      })
      .join('');
    renderActionProgress();

    $('list-mistakes').innerHTML = (report.common_mistakes || [])
      .map(
        (m) => `
      <div class="mistake-card">
        <strong>${esc(m.title || '')}</strong>
        <p>${esc(m.description || '')}</p>
        ${m.tip ? `<span class="mistake-tip">Safe Tip: ${esc(m.tip)}</span>` : ''}
      </div>`
      )
      .join('');

    $('list-portals').innerHTML = (report.useful_portals || [])
      .map(
        (p) => `
      <a href="${esc(safeUrl(p.url))}" target="_blank" rel="noopener noreferrer" class="portal-link-card">
        <strong>${esc(p.name || '')}</strong>
        <span>${esc(p.description || '')}</span>
        <span class="ext-url">${esc(p.type || 'Official Portal')} &#8599;</span>
      </a>`
      )
      .join('');

    $('rep-closing').textContent = report.closing_message || 'Aapka haq, aapke dwar! Yeh sab aapka haq hai!';

    document.querySelectorAll('.filter-btn').forEach((btn) => {
      btn.classList.toggle('active', btn.dataset.filter === state.reportFilter);
    });
  }

  function renderDocumentChecklist() {
    if (!state.activeReport) {
      $('docs-empty').hidden = false;
      $('docs-content').hidden = true;
      return;
    }
    $('docs-empty').hidden = true;
    $('docs-content').hidden = false;

    const map = new Map();
    const allSchemes = [
      ...(state.activeReport.report.definitely_qualified || []),
      ...(state.activeReport.report.state_specific || [])
    ];
    allSchemes.forEach((s) => {
      (s.documents || []).forEach((raw) => {
        const clean = raw.trim();
        if (!clean) return;
        const key = clean.toLowerCase();
        if (!map.has(key)) map.set(key, { name: clean, schemes: [] });
        map.get(key).schemes.push(s.name);
      });
    });

    const entries = Array.from(map.entries());
    const updateProgress = () => {
      const done = entries.filter(([k]) => state.checkedDocs[k]).length;
      $('docs-progress-badge').textContent = `${done} / ${entries.length} Ready`;
      $('docs-progress-bar').style.width = entries.length ? `${Math.round((done / entries.length) * 100)}%` : '0%';
    };

    $('docs-list').innerHTML = entries
      .map(([k, val]) => {
        const checked = Boolean(state.checkedDocs[k]);
        return `
          <label class="doc-check-item ${checked ? 'checked' : ''}">
            <input type="checkbox" data-doc-key="${esc(k)}" ${checked ? 'checked' : ''} />
            <div>
              <div class="doc-check-name">${esc(val.name)}</div>
              <div class="doc-check-schemes">Needed for: ${esc(val.schemes.join(', '))}</div>
            </div>
          </label>`;
      })
      .join('');
    updateProgress();
  }

  function updateChatContext() {
    const box = $('chat-context-box');
    const p = state.activeProfile || collectProfile();
    if (!p.applier_name && !state.activeReport) {
      box.innerHTML = 'No saved report yet. You can still ask general scheme questions, or run the <strong>Eligibility Finder</strong> for personalized advice.';
      return;
    }
    const count = state.activeReport
      ? (state.activeReport.report.definitely_qualified?.length || 0) +
        (state.activeReport.report.state_specific?.length || 0)
      : 0;
    box.innerHTML = `
      <strong>Applicant:</strong> ${esc(p.applier_name || 'Citizen')}<br/>
      <strong>Location:</strong> ${esc(p.state)} (${esc(p.area_type)})<br/>
      <strong>Income:</strong> ${formatINR(p.income)} / yr<br/>
      <strong>Matched Schemes:</strong> ${count ? `${count} schemes loaded` : 'Pending assessment'}
    `;
  }

  function formatSimpleMarkdown(text) {
    let html = esc(text);
    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1 ↗</a>');
    const lines = html.split('\n');
    let out = [];
    let inList = false;
    lines.forEach((line) => {
      const trimmed = line.trim();
      if (/^[-*•]\s+/.test(trimmed)) {
        if (!inList) {
          out.push('<ul>');
          inList = true;
        }
        out.push(`<li>${trimmed.replace(/^[-*•]\s+/, '')}</li>`);
      } else {
        if (inList) {
          out.push('</ul>');
          inList = false;
        }
        if (trimmed) out.push(`<p>${trimmed}</p>`);
      }
    });
    if (inList) out.push('</ul>');
    return out.join('');
  }

  function appendChatMsg(role, content, isHtml = false) {
    const wrap = $('chat-messages');
    const row = document.createElement('div');
    row.className = `chat-msg ${role}`;
    row.innerHTML = `
      <div class="msg-avatar">${role === 'user' ? 'U' : 'S'}</div>
      <div class="msg-bubble">${isHtml ? content : formatSimpleMarkdown(content)}</div>
    `;
    wrap.appendChild(row);
    wrap.scrollTop = wrap.scrollHeight;
    return row;
  }

  async function sendChat(question) {
    const msg = question.trim();
    if (!msg) return;
    $('chat-input').value = '';
    appendChatMsg('user', esc(msg), true);
    state.chatHistory.push({ role: 'user', content: msg });

    const pending = appendChatMsg('assistant', '<em>Sahayak AI is preparing your answer...</em>', true);
    $('btn-send-chat').disabled = true;

    try {
      const resp = await fetch('/api/ask-sahayak', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: msg,
          profile: state.activeProfile || collectProfile(),
          report: state.activeReport?.report || null,
          history: state.chatHistory.slice(-8),
          language: state.language
        })
      });
      const data = await resp.json();
      if (!resp.ok) throw new Error(data.detail || `Error (${resp.status})`);
      pending.querySelector('.msg-bubble').innerHTML = formatSimpleMarkdown(data.reply);
      state.chatHistory.push({ role: 'assistant', content: data.reply });
    } catch (err) {
      pending.querySelector('.msg-bubble').innerHTML = `<span style="color:#b42318;">${esc(err.message)}</span>`;
    } finally {
      $('btn-send-chat').disabled = false;
      $('chat-messages').scrollTop = $('chat-messages').scrollHeight;
    }
  }

  async function exportMarkdown() {
    if (!state.activeReport) return;
    try {
      const resp = await fetch('/api/export-markdown', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          profile: state.activeProfile || collectProfile(),
          report: state.activeReport.report,
          reference_id: state.activeReport.reference_id,
          generated_at: state.activeReport.generated_at
        })
      });
      const text = await resp.text();
      const blob = new Blob([text], { type: 'text/markdown;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `Sahayak_Report_${state.activeReport.reference_id}.md`;
      a.click();
      URL.revokeObjectURL(url);
      toast('Advisory report exported as Markdown.', 'success');
    } catch (err) {
      toast('Export failed: ' + err.message, 'error');
    }
  }

  function populateConfigUI(cfg) {
    state.config = cfg;

    const stateOpts = cfg.states.map((s) => `<option value="${esc(s)}">${esc(s)}</option>`).join('');
    $('qs-state').innerHTML = stateOpts;
    $('f-state').innerHTML = stateOpts;
    $('qs-state').value = 'Uttar Pradesh';
    $('f-state').value = 'Uttar Pradesh';

    const presetOpts = Object.entries(cfg.presets)
      .map(([k, v]) => `<option value="${esc(k)}">${esc(v.label)}</option>`)
      .join('');
    $('preset-select').innerHTML = '<option value="">Load Sample Profile...</option>' + presetOpts;

    $('needs-grid').innerHTML = cfg.daily_needs
      .map(
        (n) => `
      <label class="need-tile">
        <input type="checkbox" value="${esc(n.label)}" />
        <div>
          <div class="need-label">${esc(n.label)}</div>
          <div class="need-hi">${esc(n.hi)}</div>
        </div>
      </label>`
      )
      .join('');

    $('category-grid').innerHTML = cfg.categories
      .map(
        (c) => `
      <button type="button" class="cat-card" data-cat-id="${esc(c.id)}">
        <div class="cat-icon">
          <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            ${CAT_ICONS[c.id] || ''}
          </svg>
        </div>
        <h3>${esc(c.title)}</h3>
        <div class="cat-hi">${esc(c.hi)}</div>
        <div class="cat-examples">${esc(c.count)}</div>
      </button>`
      )
      .join('');

    $('helplines-tbody').innerHTML = cfg.helplines
      .map((h) => {
        const tel = h.number.split('/')[0].replace(/[^\d]/g, '');
        return `
        <tr>
          <td><strong>${esc(h.service)}</strong></td>
          <td>${esc(h.ministry)}</td>
          <td><a href="tel:${esc(tel)}">${esc(h.number)}</a></td>
          <td>${esc(h.hours)}</td>
          <td><a href="${esc(safeUrl(h.portal))}" target="_blank" rel="noopener noreferrer">Visit Portal &#8599;</a></td>
        </tr>`;
      })
      .join('');

    $('faqs-container').innerHTML = cfg.faqs
      .map(
        (f, i) => `
      <div class="faq-item ${i === 0 ? 'open' : ''}">
        <button type="button" class="faq-q">
          <span>${esc(f.q)}</span>
          <span class="faq-toggle" aria-hidden="true">+</span>
        </button>
        <div class="faq-a">${esc(f.a)}</div>
      </div>`
      )
      .join('');
  }

  function bindEvents() {
    $('brand-home').addEventListener('click', () => navigateTo('home'));
    $('mobile-menu-btn').addEventListener('click', () => {
      const open = $('nav-list').classList.toggle('open');
      $('mobile-menu-btn').setAttribute('aria-expanded', String(open));
    });

    document.addEventListener('click', (e) => {
      const nav = e.target.closest('[data-view]');
      if (nav) navigateTo(nav.dataset.view);

      const goto = e.target.closest('[data-goto]');
      if (goto) navigateTo(goto.dataset.goto);

      const demo = e.target.closest('[data-load-preset]');
      if (demo) {
        $('preset-select').value = demo.dataset.loadPreset;
        loadPreset(demo.dataset.loadPreset, true);
      }

      const cat = e.target.closest('[data-cat-id]');
      if (cat && state.config) {
        const info = state.config.categories.find((c) => c.id === cat.dataset.catId);
        if (info) {
          if (info.employment) $('f-employment').value = info.employment;
          if (info.gender) $('f-gender').value = info.gender;
          if (info.need) {
            const current = new Set(getSelectedNeeds());
            current.add(info.need);
            setSelectedNeeds(Array.from(current));
          }
          updateConditionalFields();
          setWizardStep(3);
          navigateTo('eligibility');
          toast(`Pre-selected category: ${info.title}`, 'info');
        }
      }

      const saveBtn = e.target.closest('[data-save-scheme]');
      if (saveBtn) toggleSaveScheme(saveBtn.dataset.saveScheme);

      const askScheme = e.target.closest('[data-ask-scheme]');
      if (askScheme) {
        const name = askScheme.dataset.askScheme;
        navigateTo('assistant');
        sendChat(`Give me step-by-step instructions to apply for "${name}", exact documents needed, and official portal/CSC tips.`);
      }

      const faqBtn = e.target.closest('.faq-q');
      if (faqBtn) faqBtn.closest('.faq-item').classList.toggle('open');

      const suggestBtn = e.target.closest('.suggest-btn');
      if (suggestBtn) sendChat(suggestBtn.dataset.q);

      const incChip = e.target.closest('[data-income]');
      if (incChip) {
        $('f-income').value = incChip.dataset.income;
        updateConditionalFields();
      }
    });

    $('preset-select').addEventListener('change', (e) => {
      if (e.target.value) loadPreset(e.target.value, false);
    });

    $('btn-font-dec').addEventListener('click', () => {
      state.fontScale = Math.max(0.875, +(state.fontScale - 0.0625).toFixed(4));
      document.documentElement.style.fontSize = `${state.fontScale * 16}px`;
    });
    $('btn-font-reset').addEventListener('click', () => {
      state.fontScale = 1;
      document.documentElement.style.fontSize = '16px';
    });
    $('btn-font-inc').addEventListener('click', () => {
      state.fontScale = Math.min(1.25, +(state.fontScale + 0.0625).toFixed(4));
      document.documentElement.style.fontSize = `${state.fontScale * 16}px`;
    });

    $('btn-contrast').addEventListener('click', () => {
      const on = document.body.classList.toggle('high-contrast');
      $('btn-contrast').setAttribute('aria-pressed', String(on));
    });

    document.querySelectorAll('.lang-btn').forEach((btn) => {
      btn.addEventListener('click', () => applyLanguage(btn.dataset.lang));
    });

    $('quick-start-form').addEventListener('submit', (e) => {
      e.preventDefault();
      $('f-state').value = $('qs-state').value;
      $('f-age').value = $('qs-age').value;
      $('f-gender').value = $('qs-gender').value;
      $('f-income').value = $('qs-income').value;
      updateConditionalFields();
      updateDigitalCard();
      setWizardStep(1);
      navigateTo('eligibility');
    });

    ['inp-name', 'inp-mobile', 'inp-email', 'inp-id-type', 'inp-id-val', 'f-state'].forEach((id) => {
      $(id).addEventListener('input', updateDigitalCard);
      $(id).addEventListener('change', updateDigitalCard);
    });

    $('inp-photo').addEventListener('change', (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (ev) => {
        state.photoDataUrl = ev.target.result;
        $('btn-remove-photo').hidden = false;
        updateDigitalCard();
        toast('Profile photograph added to e-Sahayak Card.', 'success');
      };
      reader.readAsDataURL(file);
    });

    $('btn-remove-photo').addEventListener('click', () => {
      state.photoDataUrl = DEFAULT_AVATAR;
      $('inp-photo').value = '';
      $('btn-remove-photo').hidden = true;
      updateDigitalCard();
    });

    $('btn-clear-profile').addEventListener('click', () => {
      ['inp-name', 'inp-mobile', 'inp-email', 'inp-id-val'].forEach((id) => ($(id).value = ''));
      state.photoDataUrl = DEFAULT_AVATAR;
      $('inp-photo').value = '';
      $('btn-remove-photo').hidden = true;
      updateDigitalCard();
      toast('Profile fields cleared.', 'info');
    });

    $('btn-download-card').addEventListener('click', downloadCardPNG);
    $('btn-print-card').addEventListener('click', () => window.print());

    document.querySelectorAll('.wstep').forEach((btn) => {
      btn.addEventListener('click', () => setWizardStep(Number(btn.dataset.step)));
    });
    $('btn-prev-step').addEventListener('click', () => setWizardStep(state.currentStep - 1));
    $('btn-next-step').addEventListener('click', () => setWizardStep(state.currentStep + 1));

    ['f-studying', 'f-employment', 'f-children-count', 'f-senior', 'f-income'].forEach((id) => {
      $(id).addEventListener('change', updateConditionalFields);
      $(id).addEventListener('input', updateConditionalFields);
    });

    $('needs-grid').addEventListener('change', (e) => {
      if (e.target.matches('input[type="checkbox"]')) {
        e.target.closest('.need-tile').classList.toggle('selected', e.target.checked);
      }
    });
    $('btn-clear-needs').addEventListener('click', () => setSelectedNeeds([]));

    $('eligibility-form').addEventListener('submit', submitEligibility);

    document.querySelectorAll('.filter-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.reportFilter = btn.dataset.filter;
        renderReport();
      });
    });
    $('report-search').addEventListener('input', (e) => {
      state.reportSearch = e.target.value;
      renderReport();
    });

    $('list-actions').addEventListener('change', (e) => {
      if (e.target.matches('input[data-action-key]')) {
        const key = e.target.dataset.actionKey;
        state.checkedActions[key] = e.target.checked;
        localStorage.setItem('sahayak_checked_actions', JSON.stringify(state.checkedActions));
        e.target.closest('.action-item').classList.toggle('checked', e.target.checked);
        const actions = state.activeReport?.report?.urgent_actions || [];
        const refId = state.activeReport?.reference_id || '';
        const doneCount = actions.filter((_, i) => state.checkedActions[`${refId}_${i}`]).length;
        $('action-progress-label').textContent = `${doneCount} / ${actions.length} Done`;
        $('action-progress-bar').style.width = actions.length ? `${Math.round((doneCount / actions.length) * 100)}%` : '0%';
      }
    });

    $('docs-list').addEventListener('change', (e) => {
      if (e.target.matches('input[data-doc-key]')) {
        const key = e.target.dataset.docKey;
        state.checkedDocs[key] = e.target.checked;
        localStorage.setItem('sahayak_checked_docs', JSON.stringify(state.checkedDocs));
        e.target.closest('.doc-check-item').classList.toggle('checked', e.target.checked);
        const all = document.querySelectorAll('#docs-list input[data-doc-key]');
        const done = document.querySelectorAll('#docs-list input[data-doc-key]:checked').length;
        $('docs-progress-badge').textContent = `${done} / ${all.length} Ready`;
        $('docs-progress-bar').style.width = all.length ? `${Math.round((done / all.length) * 100)}%` : '0%';
      }
    });

    $('btn-export-md').addEventListener('click', exportMarkdown);
    $('btn-print-report').addEventListener('click', () => window.print());

    $('chat-form').addEventListener('submit', (e) => {
      e.preventDefault();
      sendChat($('chat-input').value);
    });
    $('btn-clear-chat').addEventListener('click', () => {
      state.chatHistory = [];
      $('chat-messages').innerHTML = `
        <div class="chat-msg assistant">
          <div class="msg-avatar">S</div>
          <div class="msg-bubble">
            <strong>Namaste! Conversation reset.</strong><br/>
            Ask me anything about government schemes, documents, official portals, or eligibility rules in English or Hindi.
          </div>
        </div>`;
    });
  }

  async function init() {
    $('footer-date').textContent = new Date().toLocaleDateString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric'
    });
    setWizardStep(0);
    updateDigitalCard();
    bindEvents();

    try {
      const resp = await fetch('/api/config');
      const cfg = await resp.json();
      populateConfigUI(cfg);
      updateConditionalFields();
      updateDigitalCard();
    } catch (err) {
      toast('Failed to load portal configuration: ' + err.message, 'error');
    }
  }

  init();
})();
