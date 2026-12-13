/**
 * INAIPPU Client-Side Interactivity
 * - Scope state selector toggle
 * - Conditional profile questions based on occupation & state
 * - Demo profile quick-fill buttons
 * - Results filtering (Central/State & Category)
 * - Optional Text-to-Speech on Scheme Detail page
 */

document.addEventListener("DOMContentLoaded", () => {
  initScopeForm();
  initProfileForm();
  initResultsFilters();
  initTextToSpeech();
});

function initScopeForm() {
  const form = document.getElementById("scope-form");
  const stateGroup = document.getElementById("state-selector-group");
  if (!form || !stateGroup) return;

  const updateStateVisibility = () => {
    const selected = form.querySelector('input[name="level"]:checked');
    if (selected && selected.value === "central") {
      stateGroup.style.display = "none";
    } else {
      stateGroup.style.display = "block";
    }
  };

  form.querySelectorAll('input[name="level"]').forEach((radio) => {
    radio.addEventListener("change", updateStateVisibility);
  });
  updateStateVisibility();
}

function initProfileForm() {
  const form = document.getElementById("profile-form");
  if (!form) return;

  const occSelect = document.getElementById("occupation");
  const stateSelect = document.getElementById("profile-state");
  const conditionalFields = form.querySelectorAll(".conditional-field");
  const conditionalBox = document.getElementById("conditional-fields");

  const updateConditionalFields = () => {
    const occ = occSelect ? occSelect.value : "";
    const state = stateSelect ? stateSelect.value : "";
    let visibleCount = 0;

    conditionalFields.forEach((field) => {
      const allowedOccs = (field.dataset.showFor || "").split(",");
      const tnOnly = field.dataset.tnOnly === "true";

      const matchesOcc = allowedOccs.includes(occ);
      const matchesState = !tnOnly || state === "Tamil Nadu";

      if (matchesOcc && matchesState) {
        field.style.display = "flex";
        visibleCount += 1;
      } else {
        field.style.display = "none";
      }
    });

    if (conditionalBox) {
      conditionalBox.style.display = visibleCount > 0 ? "block" : "none";
    }
  };

  if (occSelect) occSelect.addEventListener("change", updateConditionalFields);
  if (stateSelect) stateSelect.addEventListener("change", updateConditionalFields);
  updateConditionalFields();

  // Demo profile quick-fill buttons
  const demoFarmerBtn = document.getElementById("demo-farmer-btn");
  if (demoFarmerBtn) {
    demoFarmerBtn.addEventListener("click", () => {
      setField("age", "45");
      setField("profile-state", "Tamil Nadu");
      setField("occupation", "farmer");
      setField("owns_cultivable_land", "yes");
      setField("is_income_tax_payer", "no");
      setField("is_govt_employee", "no");
      updateConditionalFields();
    });
  }

  const demoStudentBtn = document.getElementById("demo-student-btn");
  if (demoStudentBtn) {
    demoStudentBtn.addEventListener("click", () => {
      setField("age", "19");
      setField("profile-state", "Tamil Nadu");
      setField("occupation", "student");
      setField("gender", "female");
      setField("annual_family_income", "below_2_5_lakh");
      setField("enrolled_higher_education", "yes");
      setField("studied_tn_govt_school", "yes");
      updateConditionalFields();
    });
  }
}

function setField(id, value) {
  const el = document.getElementById(id);
  if (el) el.value = value;
}

function initResultsFilters() {
  const levelFilter = document.getElementById("filter-level");
  const catFilter = document.getElementById("filter-category");
  const cards = document.querySelectorAll(".scheme-card");

  if (!levelFilter || !catFilter || cards.length === 0) return;

  const applyFilters = () => {
    const levelVal = levelFilter.value;
    const catVal = catFilter.value;

    cards.forEach((card) => {
      const cardLevel = card.dataset.level;
      const cardCat = card.dataset.category;

      const matchLevel = levelVal === "all" || cardLevel === levelVal;
      const matchCat = catVal === "all" || cardCat === catVal;

      card.style.display = matchLevel && matchCat ? "flex" : "none";
    });
  };

  levelFilter.addEventListener("change", applyFilters);
  catFilter.addEventListener("change", applyFilters);
}

function initTextToSpeech() {
  const ttsBtn = document.getElementById("tts-btn");
  const ttsContent = document.getElementById("tts-content");
  if (!ttsBtn || !ttsContent) return;

  if (!("speechSynthesis" in window)) {
    ttsBtn.disabled = true;
    ttsBtn.title = ttsBtn.dataset.unsupported || "Voice not supported";
    return;
  }

  let speaking = false;
  const langMap = { en: "en-IN", ta: "ta-IN", hi: "hi-IN" };

  ttsBtn.addEventListener("click", () => {
    if (speaking) {
      window.speechSynthesis.cancel();
      speaking = false;
      ttsBtn.textContent = ttsBtn.dataset.playLabel;
      return;
    }

    const text = ttsContent.innerText.trim();
    const utterance = new SpeechSynthesisUtterance(text);
    const appLang = ttsBtn.dataset.lang || "en";
    utterance.lang = langMap[appLang] || "en-IN";
    utterance.rate = 0.95;

    utterance.onend = () => {
      speaking = false;
      ttsBtn.textContent = ttsBtn.dataset.playLabel;
    };
    utterance.onerror = () => {
      speaking = false;
      ttsBtn.textContent = ttsBtn.dataset.playLabel;
    };

    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utterance);
    speaking = true;
    ttsBtn.textContent = ttsBtn.dataset.stopLabel;
  });

  window.addEventListener("beforeunload", () => {
    window.speechSynthesis.cancel();
  });
}
