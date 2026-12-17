/* Cinematic Scrollytelling Controller — Smooth Single-Step Section Snap + 3D Physics + Natural EN/TR */

const I18N = {
  en: {
    page_title: "Beyond Prompt Memory — A Visual Story of Activation Steering",
    nav_story: "The Story",
    nav_sandbox: "Physics Sandbox",
    nav_results: "Empirical Results",
    nav_repo: "GitHub & Full Paper ↗",
    ch0_kicker: "An Interactive Visual Essay • Qwen/Qwen3-8B",
    ch0_title: "Beyond Prompt<br /><em>Memory.</em>",
    ch0_deck:
      "How can a language model remember your preferences across sessions—without repeating your instructions in every prompt? Scroll to travel inside a 36-layer neural network.",
    ch0_fact1: "Conciseness via Layer 22 vector, 0 prompt tokens",
    ch0_fact2: "Selective text baseline (strongest overall)",
    ch0_fact3: "Hybrid multi-session score (-18.3 tok/turn)",
    ch0_scroll: "Scroll to begin",
    ch1_kicker: "01 • Inside the Model",
    ch1_title: "Words dissolve into waves of numbers.",
    ch1_p1:
      "When you ask <strong>&ldquo;How does DNS work?&rdquo;</strong>, a language model never reads letters the way humans do. Each piece of text becomes a floating coordinate—a <strong>token vector</strong>—entering the front of the network.",
    ch1_p2:
      "Watch the translucent prisms on the right fire signals across curved synaptic connections. Every firing neuron adds its small piece of meaning, passing a richer electrical pattern forward to the next column.",
    ch1_note:
      "Think of an LLM as an optical prism made of billions of learned weights: your prompt enters as light, and each synaptic hop bends it closer to the right answer.",
    ch2_kicker: "02 • The Residual Stream",
    ch2_title: "Thirty-six glass chambers of thought.",
    ch2_p1:
      "In <strong>Qwen/Qwen3-8B</strong>, your question travels through <strong>36 consecutive decoder layers</strong>. Running straight through all 36 glass plates is a shared river of information called the <strong>residual stream</strong>.",
    ch2_p2:
      "Early layers decode grammar and vocabulary. Middle layers (around Layers 16–24) shape <em>how</em> the answer is structured—concise or detailed, prose or bullet points. Final layers crystallize the exact next word.",
    ch2_tag: "36 layers • 4,096 dims",
    ch3_kicker: "03 • The Status Quo",
    ch3_title: "Today, assistants simply repeat themselves.",
    ch3_p1:
      "Suppose you tell an assistant: <em>&ldquo;From now on, be concise, use bullet points, and expand technical acronyms.&rdquo;</em> In a brand-new session, the model has forgotten everything.",
    ch3_p2:
      "To fake memory, traditional systems pile heavy <strong>blue prompt tokens</strong> in front of Layer 0 on every single request. Every rule must be re-read across all 36 layers—and irrelevant rules in a full profile can actively collide with each other.",
    ch3_note:
      "In our experiment, injecting a full user profile dropped acronym-expansion accuracy from <strong>75% down to 40%</strong> because the stored &ldquo;be concise&rdquo; rule fought against spelling acronyms out.",
    ch4_kicker: "04 • Our Approach",
    ch4_title: "Isolating a pure direction of style.",
    ch4_p1:
      "What if we could capture a preference as a single geometric arrow inside the model—without modifying weights or repeating prompt text?",
    ch4_p2:
      "We run <strong>108 paired questions</strong> through Qwen3-8B twice: the upper blue stream <em>with</em> the preference instruction, and the lower grey stream <em>without</em> it. Subtracting the two thoughts cancels out the topic and leaves one <strong>copper direction vector</strong>.",
    ch4_tag: "108 paired tasks",
    btn_sub_on: "<span>Simulate Subtraction (h<sub>with</sub> &minus; h<sub>without</sub>)</span>",
    btn_sub_off: "<span>Reset Dual Streams (h<sub>with</sub> &amp; h<sub>without</sub>)</span>",
    ch5_kicker: "05 • Interactive 3D Physics Simulation",
    sb_joint_lbl: "Joint Success",
    sb_task_lbl: "Fact Accuracy",
    sb_tok_lbl: "Extra Tokens",
    sb_zero_title: "Zero-alpha identity control.",
    sb_zero_narration:
      "Zero-coefficient control (α = 0.00): steering hooks execute an exact no-op—matching Baseline token-for-token with flat, unbent streamlines.",
    pref_concise: "Concise · L22",
    pref_structured: "Structured · L24",
    pref_acronyms: "Acronyms · L20",
    pref_combine: "Combine · L22+L24",
    ch6_kicker: "06 • Empirical Reality",
    ch6_title: "Where vectors shine—and where text still wins.",
    ch6_deck:
      "Across <strong>1,350+ controlled generations</strong> on one NVIDIA L4 GPU, we benchmarked five methods on the exact same model and decoding rules. No cherry-picking: every gain, OOD cliff, and vector collision is reported below.",
    tab_single: "Single Preference (n=120)",
    tab_concise: "Concise Style (n=40)",
    tab_ood: "Unseen Task OOD (n=30)",
    tab_multi: "Multi-Preference (n=48)",
    tab_e2e: "End-to-End Multi-Session (n=90)",
    stats_summary: "Statistical significance (95% bootstrap CIs & exact McNemar p-values)",
    tk1_title: "Style steers; vocabulary resists.",
    tk1_body:
      "Conciseness jumps <strong>+40 pp</strong> via Layer 22 with 97.5% factual accuracy, while expanding arbitrary acronyms falls below baseline—because lexical facts cannot ride a single global arrow.",
    tk2_title: "Two vectors collide in flight.",
    tk2_body:
      "Adding Concise (L22) and Structured (L24) simultaneously creates destructive interference: joint success collapses to <strong>8.3%</strong> and task accuracy drops from 75% to 54%.",
    tk3_title: "Hybrid closes the multi-session gap.",
    tk3_body:
      "Routing style to vectors and lexical rules to text matches selective text memory in end-to-end dialogues (<strong>84.4% vs 83.3%</strong>) while saving 18.3 input tokens per turn.",
    replay_kicker: "Real Model Transcripts • Qwen/Qwen3-8B",
    replay_extra_sum: "Inspect the remaining 3 methods & full extraction trace",
    close_title: "Want the full math, code & dataset?",
    close_body:
      "Every contrastive vector script, 180-example leakage-free benchmark, Colab GPU notebook, and the 6-page research paper are open source on GitHub.",
    close_paper: "Read 6-Page Paper ↗",
    close_repo: "Explore Repository",
    layer_word: "Layer",
    session_word: "Session",
    extractor_lbl: "LLM Extractor:",
    stored_lbl: "Stored Profile:",
    active_lbl: "Active This Turn:",
    suppressed_lbl: "One-Shot Suppressed:",
    empty_word: "empty",
    none_word: "none",
    state_only_msg: (nextIdx) =>
      `This session updates the user's memory state only. Select <strong>S${nextIdx}</strong> above to compare how the model answers in a fresh session with zero conversation history.`,
    verdict_pass: "PASS",
    verdict_isolated: "0 LEAK · ISOLATED",
    verdict_fail: "FAIL",
    mech_none: "No preference applied",
    mech_vec: "Vector",
    mech_prompt: "Prompt",
    words_unit: "words",
    in_tok: "in",
    user_a: "User A",
    methods: {
      baseline: "Baseline",
      full_profile: "Full Profile",
      selective_text: "Selective Text",
      steering: "Steering",
      hybrid: "Hybrid",
    },
    scenarios: {
      ms_A_persist_concise_01: "Persistence & OOD",
      ms_B_override_expand_acronyms_01: "One-Shot Exception",
      ms_C_cancel_structured_01: "Cancellation",
      ms_E_isolation_expand_acronyms_01: "Cross-User Isolation",
    },
    edCaptions: {
      single:
        "Track 1 Single-Preference (n = 120): Pure Steering significantly beats Baseline (+14.2 pp, p = 0.0095) with zero extra prompt tokens, while Selective Text leads overall at 80.0%.",
      concise:
        "Stylistic Behavior — Concise (n = 40): Activation steering delivers a +40.0 pp jump over Baseline (25% -> 65%) while preserving 97.5% factual accuracy.",
      ood:
        "Held-Out Unseen Task Family — Option Comparison (n = 30): Never seen during vector extraction or validation. Steering drops -27.8 pp out-of-distribution; Selective Text holds at 73.3%.",
      multi:
        "Multi-Preference Composition (n = 48): Summing 2–3 vectors creates severe interference (8.3% joint, 54.2% task accuracy). Selective Text remains most resilient at 41.7% (89.6% task).",
      e2e:
        "Track 2 End-to-End Multi-Session (36 Scenarios, n = 90 Task Turns): With natural-language preference extraction, Hybrid (84.4%) matches Selective Text (83.3%, p = 1.0) while saving -18.3 input tokens per turn.",
    },
    sandbox: {
      concise: {
        title: "Bend the stream at Layer 22.",
        narration:
          "Zero prompt text. At Layer 22, the copper force field draws streamlines cleanly inward—jumping conciseness to 91.7% validation success at 100% factual accuracy.",
        sampleAtZero:
          'Baseline (α=0.0): "DNS stands for Domain Name System, and it plays a crucial role in computer networking by translating human-readable domain names..." (125+ words, exceeds limit)',
        sampleAtSteer:
          'Steered @ L22 (α=1.5): "Domain Name System (DNS) maps hostnames to IP addresses via hierarchical resolvers and caches records using TTL." (19 words, 100% facts kept)',
      },
      structured: {
        title: "Partition the stream at Layer 24.",
        narration:
          "At Layer 24, the force field partitions the residual stream into three crisp parallel bands—eliciting structured bullet formatting (83.3% validation joint success) without prompting.",
        sampleAtZero:
          "Baseline (α=0.0): Unprompted prose or inconsistent headings without guaranteed bullet structure.",
        sampleAtSteer:
          "Steered @ L24 (α=1.0):\n- Reuses open sockets to cut handshake latency\n- Caps concurrent load to prevent DB exhaustion\n- Recycles idle connections safely.",
      },
      expand_acronyms: {
        title: "Weak lexical drift at Layer 20.",
        narration:
          "Notice the disorganized field arrows: expanding arbitrary domain acronyms (MVCC, FPGA, DNS) requires lexical recall, not a global style shift—capping validation at 50.0%.",
        sampleAtZero:
          "Baseline (α=0.0): Naturally expands common acronyms ~57% of the time, but misses specialized acronyms.",
        sampleAtSteer:
          "Steered @ L20 (α=1.5): Peaks at 50.0% adherence (100% task accuracy)—so our Hybrid router automatically keeps acronym expansion in text.",
      },
      combine: {
        title: "Collision across Layers 22 & 24.",
        narration:
          "Destructive multi-vector interference: activating Layer 22 (Concise) and Layer 24 (Structured) simultaneously twists streamlines into turbulence—collapsing multi-preference accuracy to 8.3%.",
        sampleAtZero:
          "Baseline (α=0.0): 8.3% multi-preference joint success, 75.0% factual task accuracy.",
        sampleAtSteer:
          'Real Failure (mp_cs_qa_01): Emits 10 telegram bullets ("- faster deployments: pre-built, tested servers..."), hits 85/75 words, drops required fact "no_drift" (54.2% task accuracy).',
      },
    },
  },
  tr: {
    page_title: "Beyond Prompt Memory — Aktivasyon Yönlendirmesinin Görsel Anlatımı",
    nav_story: "Hikâye",
    nav_sandbox: "3B Simülasyon",
    nav_results: "Sonuçlar",
    nav_repo: "GitHub & Makale ↗",
    ch0_kicker: "İnteraktif Görsel Çalışma • Qwen/Qwen3-8B",
    ch0_title: "Beyond Prompt<br /><em>Memory.</em>",
    ch0_deck:
      "Bir dil modeli, kurallarınızı her sohbette baştan yazmadan yeni oturumlarda nasıl hatırlayabilir? 36 katmanlı bir sinir ağının içinde yolculuğa çıkmak için aşağı kaydırın.",
    ch0_fact1: "Katman 22 vektörüyle daha kısa yanıtlar, 0 ek prompt tokenı",
    ch0_fact2: "Seçici metin belleği (genel olarak en yüksek başarı)",
    ch0_fact3: "Hibrit çok oturumlu başarı (tur başına 18,3 token daha az)",
    ch0_scroll: "Başlamak için kaydırın",
    ch1_kicker: "01 • Modelin İçi",
    ch1_title: "Kelimeler sayı dalgalarına dönüşür.",
    ch1_p1:
      "Modele <strong>&ldquo;DNS nasıl çalışır?&rdquo;</strong> diye sorduğunuzda, model harfleri bizim gibi okumaz. Her kelime parçası sayısal bir koordinata—bir <strong>token vektörüne</strong>—dönüşerek ağın girişinden içeri girer.",
    ch1_p2:
      "Sağdaki cam prizmaların eğrisel sinapslar boyunca sinyal göndermesini izleyin. Uyarılan her nöron anlama kendi küçük katkısını ekleyerek sinyali bir sonraki katmana taşır.",
    ch1_note:
      "Büyük bir dil modelini milyarlarca ağırlıktan oluşan dev bir prizma gibi düşünebilirsiniz: Sorunuz ışık gibi içeri girer ve her sinaptik adımda doğru cevaba doğru şekillenir.",
    ch2_kicker: "02 • Ana Bilgi Akışı",
    ch2_title: "Otuz altı katmanlı düşünce koridoru.",
    ch2_p1:
      "<strong>Qwen/Qwen3-8B</strong> modelinde sorunuz art arda <strong>36 katmandan</strong> geçer. Tüm bu cam katmanların ortasından kesintisiz akan ortak bilgi hattına <strong>residual stream</strong> (ana bilgi akışı) adı verilir.",
    ch2_p2:
      "İlk katmanlar dilbilgisini ve temel kavramları çözer. Orta katmanlar (Katman 16–24) cevabın <em>nasıl</em> verileceğini—kısa mı uzun mu, düz yazı mı madde listesi mi olacağını—belirler. Son katmanlar ise ekrana yazılacak kelimeyi seçer.",
    ch2_tag: "36 katman • 4.096 boyut",
    ch3_kicker: "03 • Mevcut Yöntemin Sorunu",
    ch3_title: "Bugün asistanlar aslında hatırlamıyor, tekrar okuyor.",
    ch3_p1:
      "Bir asistana <em>&ldquo;Bundan sonra kısa yaz, madde listesi kullan ve teknik kısaltmaları aç&rdquo;</em> dediğinizi varsayalım. Yeni bir sohbet açtığınızda model bunların hiçbirini bilmez.",
    ch3_p2:
      "Bunu aşmak için mevcut uygulamalar, her sorunuzun önüne o kuralları gizlice <strong>mavi prompt tokenları</strong> olarak yeniden yapıştırır. Model her istekte tüm kuralları 36 katman boyunca baştan okur—üstelik profil büyüdükçe bir kural diğerini bozabilir.",
    ch3_note:
      "Deneyimizde kullanıcının tüm profilini her istekte metin olarak vermek, kısaltma açma başarısını <strong>%75'ten %40'a düşürdü</strong>; çünkü profildeki &ldquo;kısa yaz&rdquo; talimatı kısaltmaları uzun uzun açmayı engelledi.",
    ch4_kicker: "04 • Bizim Yöntemimiz",
    ch4_title: "Üslubun model içindeki yönünü bulmak.",
    ch4_p1:
      "Peki bir tercihi, modelin ağırlıklarını değiştirmeden ve her seferinde metinle tekrarlamadan, modelin içindeki tek bir yön oku olarak çıkarabilir miyiz?",
    ch4_p2:
      "<strong>108 farklı soruyu</strong> Qwen3-8B'den iki kez geçiriyoruz: Üstteki mavi akışta tercih talimatı var, alttaki gri akışta yok. İki durumun farkını aldığımızda sorunun konusu birbirini götürür; geriye yalnızca o üslubu temsil eden tek bir <strong>bakır yön vektörü</strong> kalır.",
    ch4_tag: "108 eşleştirilmiş soru",
    btn_sub_on: "<span>Farkı Hesapla (h<sub>talimatlı</sub> &minus; h<sub>bazal</sub>)</span>",
    btn_sub_off: "<span>İki Akışı Tekrar Ayır (h<sub>talimatlı</sub> &amp; h<sub>bazal</sub>)</span>",
    ch5_kicker: "05 • İnteraktif 3B Fizik Simülasyonu",
    sb_joint_lbl: "Birleşik Başarı",
    sb_task_lbl: "Doğruluk",
    sb_tok_lbl: "Ek Prompt Tokenı",
    sb_zero_title: "Etki kapalı (α = 0): Temel modelle birebir aynı.",
    sb_zero_narration:
      "Güç katsayısı α = 0,00 olduğunda yönlendirme kancası hiçbir müdahalede bulunmaz. Akış çizgileri dümdüz ilerler ve model Temel Model (Baseline) ile harfi harfine aynı cevabı verir.",
    pref_concise: "Kısa Yanıt · L22",
    pref_structured: "Madde Listesi · L24",
    pref_acronyms: "Kısaltma Açma · L20",
    pref_combine: "İkisini Birleştir · L22+L24",
    ch6_kicker: "06 • Deney Sonuçları",
    ch6_title: "Vektörlerin işe yaradığı ve metnin hâlâ üstün olduğu durumlar.",
    ch6_deck:
      "Tek bir NVIDIA L4 ekran kartında <strong>1.350'den fazla kontrollü üretimle</strong> beş yaklaşımı aynı model ve aynı ayarlarla karşılaştırdık. Yalnızca başarılı örnekleri değil; modelin nerede parladığını ve nerede zorlandığını şeffaf biçimde paylaşıyoruz.",
    tab_single: "Tek Tercih (n=120)",
    tab_concise: "Kısa Yanıt (n=40)",
    tab_ood: "Yeni Görev Türü OOD (n=30)",
    tab_multi: "Çoklu Tercih (n=48)",
    tab_e2e: "Çok Oturumlu Uçtan Uca (n=90)",
    stats_summary: "İstatistiksel testler (%95 bootstrap güven aralıkları ve kesin McNemar p-değerleri)",
    tk1_title: "Üslup kolayca yönlenir, sözlüksel bilgi zorlanır.",
    tk1_body:
      "Kısa yanıt verme Katman 22 vektörüyle %97,5 doğruluk korunarak <strong>+40 puan</strong> artıyor. Ancak her kısaltmanın açılımını bilip yazmak üslup değil sözlüksel bilgi gerektirdiği için tek bir vektörle çözülemiyor.",
    tk2_title: "İki vektör aynı anda uygulandığında çakışıyor.",
    tk2_body:
      "Kısa Yanıt (L22) ve Madde Listesi (L24) vektörlerini aynı anda toplamak iç akışta girişim yaratıyor: birleşik başarı <strong>%8,3'e</strong>, bilgi doğruluğu ise %75'ten %54'e düşüyor.",
    tk3_title: "Hibrit yaklaşım çok oturumlu senaryoda farkı kapatıyor.",
    tk3_body:
      "Biçimsel tercihleri vektörle, sözlüksel kuralları ise kısa metinle veren hibrit yapı; uçtan uca diyaloglarda seçici metinle başa baş sonuç alırken (<strong>%84,4 vs %83,3</strong>) tur başına 18,3 token tasarruf sağlıyor.",
    replay_kicker: "Gerçek Model Kayıtları • Qwen/Qwen3-8B (Orijinal İngilizce Çıktılar)",
    replay_extra_sum: "Diğer 3 yöntemin yanıtlarını ve sistem izini göster",
    close_title: "Tüm kod, veri seti ve teknik rapora göz atın.",
    close_body:
      "Vektör çıkarma kodları, sızıntısız 180 soruluk test seti, Colab GPU notebook'u ve 6 sayfalık İngilizce araştırma raporu GitHub'da açık kaynak olarak yer alıyor.",
    close_paper: "6 Sayfalık Raporu Oku ↗",
    close_repo: "GitHub Deposu",
    layer_word: "Katman",
    session_word: "Oturum",
    extractor_lbl: "Tercih Çıkarıcı:",
    stored_lbl: "Kayıtlı Tercihler:",
    active_lbl: "Bu Turda Etkin:",
    suppressed_lbl: "Bu Turluk Bastırılan:",
    empty_word: "yok",
    none_word: "yok",
    state_only_msg: (nextIdx) =>
      `Bu oturum yalnızca kullanıcının tercih hafızasını günceller. Modelin önceki sohbeti görmeden bir sonraki yeni oturumda nasıl yanıt verdiğini kıyaslamak için yukarıdan <strong>S${nextIdx}</strong> sekmesine geçin.`,
    verdict_pass: "BAŞARILI",
    verdict_isolated: "0 SIZINTI · İZOLE",
    verdict_fail: "BAŞARISIZ",
    mech_none: "Tercih uygulanmadı",
    mech_vec: "Vektör",
    mech_prompt: "Metin",
    words_unit: "kelime",
    in_tok: "girdi",
    user_a: "Kullanıcı A",
    methods: {
      baseline: "Temel",
      full_profile: "Tam Profil",
      selective_text: "Seçici Metin",
      steering: "Yönlendirme",
      hybrid: "Hibrit",
    },
    scenarios: {
      ms_A_persist_concise_01: "Kalıcılık & Yeni Görev",
      ms_B_override_expand_acronyms_01: "Tek Seferlik İstisna",
      ms_C_cancel_structured_01: "Tercih İptali",
      ms_E_isolation_expand_acronyms_01: "Kullanıcı İzolasyonu",
    },
    edCaptions: {
      single:
        "Deney 1 — Tek Tercih (n = 120): Saf Yönlendirme, prompt'a tek kelime eklemeden Temel Modeli anlamlı biçimde geçiyor (+14,2 puan, p = 0,0095). Genel lider ise %80,0 ile Seçici Metin.",
      concise:
        "Biçimsel Tercih — Kısa Yanıt (n = 40): Aktivasyon yönlendirmesi, bilgi doğruluğunu %97,5 düzeyinde koruyarak Temel Modele göre +40,0 puan artış (%25 → %65) sağlıyor.",
      ood:
        "Hiç Görülmemiş Görev Türü — Seçenek Karşılaştırma (n = 30): Vektör çıkarımında bu görev türü hiç kullanılmadı. Yönlendirme yeni görevde -27,8 puan gerilerken, Seçici Metin %73,3 ile istikrarını koruyor.",
      multi:
        "Çoklu Tercih Birleşimi (n = 48): Birden fazla vektörü aynı anda toplamak güçlü girişim oluşturuyor (%8,3 başarı, %54,2 doğruluk). Seçici Metin %41,7 başarı (%89,6 doğruluk) ile açık ara en dayanıklı seçenek.",
      e2e:
        "Deney 2 — Çok Oturumlu Uçtan Uca (36 Senaryo, n = 90 Tur): Doğal dilden tercih çıkarımıyla birlikte Hibrit (%84,4), Seçici Metin ile başa baş (%83,3, p = 1,0) performans verirken tur başına 18,3 girdi tokenı tasarruf ediyor.",
    },
    sandbox: {
      concise: {
        title: "Katman 22'de akışı odaklayın.",
        narration:
          "Prompt'a tek kelime talimat eklemeden: Katman 22'deki yön vektörü bilgi akışını pürüzsüzce daraltıyor ve %100 bilgi doğruluğuyla %91,7 doğrulama başarısına ulaşıyor.",
        sampleAtZero:
          'Temel Model (α=0.0): "DNS stands for Domain Name System, and it plays a crucial role..." (125+ kelime — kısalık sınırını aşıyor)',
        sampleAtSteer:
          'Yönlendirme @ L22 (α=1.5): "Domain Name System (DNS) maps hostnames to IP addresses via hierarchical resolvers and caches records using TTL." (19 kelime — tüm temel bilgiler eksiksiz)',
      },
      structured: {
        title: "Katman 24'te yanıtı maddelere ayırın.",
        narration:
          "Katman 24'teki kuvvet alanı akışı üç düzenli paralel şeride bölüyor; modele hiç metin talimatı vermeden %83,3 oranında düzenli madde listesi elde ediliyor.",
        sampleAtZero:
          "Temel Model (α=0.0): Talimat verilmediğinde düz paragraf veya tutarsız başlıklar üretiliyor.",
        sampleAtSteer:
          "Yönlendirme @ L24 (α=1.0):\n- Açık bağlantıları yeniden kullanarak gecikmeyi azaltır\n- Eşzamanlı yükü sınırlayarak veritabanının kilitlenmesini önler\n- Boştaki bağlantıları güvenle havuza geri döndürür.",
      },
      expand_acronyms: {
        title: "Katman 20'de kısaltma açma neden zorlanır?",
        narration:
          "Dağınık kuvvet oklarına dikkat edin: MVCC, FPGA veya DNS gibi kısaltmaların tam açılımını yazmak bir üslup ayarı değil sözlüksel hafıza gerektirir; bu yüzden başarı %50,0'da kalır.",
        sampleAtZero:
          "Temel Model (α=0.0): Bilinen kısaltmaları kendiliğinden ~%57 oranında açıyor, ancak uzmanlık kısaltmalarını atlıyor.",
        sampleAtSteer:
          "Yönlendirme @ L20 (α=1.5): En fazla %50,0 uyuma çıkabiliyor (%100 doğruluk). Bu yüzden Hibrit sistemimiz kısaltma açmayı otomatik olarak metin yoluna bırakıyor.",
      },
      combine: {
        title: "Katman 22 ve 24'te vektör çakışması.",
        narration:
          "İki vektör aynı anda uygulandığında yıkıcı girişim oluşur: Katman 22 (Kısa Yanıt) ve Katman 24 (Madde Listesi) akışı girdaba sokar, çoklu tercih başarısı %8,3'e iner.",
        sampleAtZero:
          "Temel Model (α=0.0): %8,3 çoklu tercih başarısı, %75,0 bilgi doğruluğu.",
        sampleAtSteer:
          'Gerçek Hata Örneği (mp_cs_qa_01): Model 10 adet çok kısa telgraf maddesi üretiyor ("- faster deployments: pre-built, tested servers..."), 75 kelime sınırını 85 kelimeyle aşıyor ve önemli bir bilgiyi ("no_drift") unutuyor (%54,2 doğruluk).',
      },
    },
  },
};

export async function bootCinematicStory(DATA, initCinematicScene) {
  let THREE = null;
  let motion = null;
  try {
    [THREE, motion] = await Promise.all([
      import("https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js"),
      import("https://cdn.jsdelivr.net/npm/motion@11.15.0/+esm"),
    ]);
  } catch (err) {
    try {
      [THREE, motion] = await Promise.all([
        import("https://esm.sh/three@0.170.0"),
        import("https://esm.sh/motion@11.15.0"),
      ]);
    } catch (err2) {
      console.warn("CDN import fallback:", err2);
    }
  }

  const stage = THREE
    ? initCinematicScene(THREE)
    : { setChapter: () => {}, setSandbox: () => {}, setExtracted: () => {} };

  let lang = "en";
  try {
    const saved = localStorage.getItem("bpm_lang");
    if (saved === "tr" || saved === "en") lang = saved;
  } catch (_) {}

  const T = () => I18N[lang];

  const progressBar = document.getElementById("progress-bar");
  const webglEl = document.getElementById("webgl-stage");
  const washEl = document.getElementById("story-wash");
  const railDots = Array.from(document.querySelectorAll(".rail-dot"));
  const chapters = Array.from(document.querySelectorAll("[data-chapter]"));

  let activeChapter = 0;

  function applyChapter(ch) {
    activeChapter = ch;
    stage.setChapter(ch);
    railDots.forEach((d, idx) => d.classList.toggle("active", idx === ch));

    if (washEl) {
      washEl.classList.remove("is-hero", "is-sandbox", "is-editorial");
      if (ch === 0) washEl.classList.add("is-hero");
      else if (ch === 5) washEl.classList.add("is-sandbox");
      else if (ch === 6) washEl.classList.add("is-editorial");
    }
    if (webglEl) {
      webglEl.style.opacity = ch === 6 ? "0.22" : "1";
    }
  }

  // --- Silky Controlled Single-Step Section Scroller (Prevents Accidental Skipping) ---
  let isAnimatingScroll = false;
  let wheelLockUntil = 0;
  let wheelAccum = 0;
  let wheelResetTimer = null;

  function easeInOutCubic(t) {
    return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  }

  function smoothScrollToChapter(targetIdx) {
    const clamped = Math.max(0, Math.min(chapters.length - 1, targetIdx));
    const targetEl = chapters[clamped];
    if (!targetEl) return;

    const startY = window.scrollY;
    const endY = targetEl.offsetTop;
    if (Math.abs(endY - startY) < 4) {
      applyChapter(clamped);
      return;
    }

    isAnimatingScroll = true;
    applyChapter(clamped);
    const duration = 820;
    const startTime = performance.now();

    function step(now) {
      const elapsed = now - startTime;
      const t = Math.min(1, elapsed / duration);
      const eased = easeInOutCubic(t);
      window.scrollTo(0, startY + (endY - startY) * eased);
      if (t < 1) {
        requestAnimationFrame(step);
      } else {
        window.scrollTo(0, endY);
        isAnimatingScroll = false;
        // Brief inertia cooldown so fast trackpad momentum stops cleanly at this chapter
        wheelLockUntil = performance.now() + 260;
        wheelAccum = 0;
      }
    }
    requestAnimationFrame(step);
  }

  // Intercept wheel on story chapters (0..5) so each scroll advances exactly ONE chapter smoothly.
  // Inside Chapter 6 (long editorial section), allow normal reading scroll; scrolling up at the very top snaps cleanly back to Chapter 5.
  window.addEventListener(
    "wheel",
    (e) => {
      if (e.ctrlKey || e.metaKey) return; // Allow browser pinch-zoom

      // Allow native scroll inside scrollable sub-containers if any
      const ch6 = chapters[6];
      const ch6Top = ch6 ? ch6.offsetTop : Infinity;
      const inLongEditorial = window.scrollY >= ch6Top - 8;

      if (inLongEditorial) {
        if (e.deltaY < 0 && window.scrollY <= ch6Top + 14) {
          e.preventDefault();
          const now = performance.now();
          if (isAnimatingScroll || now < wheelLockUntil) return;
          smoothScrollToChapter(5);
        }
        return;
      }

      e.preventDefault();
      const now = performance.now();
      if (isAnimatingScroll || now < wheelLockUntil) return;

      wheelAccum += e.deltaY;
      clearTimeout(wheelResetTimer);
      wheelResetTimer = setTimeout(() => {
        wheelAccum = 0;
      }, 140);

      // Require a deliberate scroll gesture threshold so tiny trackpad jitters never misfire
      if (Math.abs(wheelAccum) < 28) return;

      const dir = wheelAccum > 0 ? 1 : -1;
      wheelAccum = 0;
      smoothScrollToChapter(activeChapter + dir);
    },
    { passive: false }
  );

  // Keyboard navigation (ArrowDown / ArrowUp / PageDown / PageUp) snaps cleanly by 1 chapter in story zone
  window.addEventListener("keydown", (e) => {
    const tag = (document.activeElement && document.activeElement.tagName) || "";
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;

    const ch6 = chapters[6];
    const ch6Top = ch6 ? ch6.offsetTop : Infinity;
    const inLongEditorial = window.scrollY >= ch6Top - 8;

    if (e.key === "ArrowDown" || e.key === "PageDown" || (e.key === " " && !e.shiftKey)) {
      if (!inLongEditorial) {
        e.preventDefault();
        if (!isAnimatingScroll) smoothScrollToChapter(activeChapter + 1);
      }
    } else if (e.key === "ArrowUp" || e.key === "PageUp") {
      if (!inLongEditorial || window.scrollY <= ch6Top + 14) {
        e.preventDefault();
        if (!isAnimatingScroll) smoothScrollToChapter(activeChapter - 1);
      }
    }
  });

  // Wire anchor links and rail dots to the exact same silky chapter stepper
  document.querySelectorAll('a[href^="#ch-"]').forEach((link) => {
    link.addEventListener("click", (e) => {
      const id = link.getAttribute("href").slice(1);
      const idx = chapters.findIndex((c) => c.id === id);
      if (idx >= 0) {
        e.preventDefault();
        smoothScrollToChapter(idx);
      }
    });
  });

  railDots.forEach((dot, idx) => {
    dot.addEventListener("click", () => smoothScrollToChapter(idx));
  });

  function onScroll() {
    const maxScroll = Math.max(1, document.body.scrollHeight - window.innerHeight);
    const frac = Math.min(1, Math.max(0, window.scrollY / maxScroll));
    if (progressBar) progressBar.style.width = `${(frac * 100).toFixed(2)}%`;

    if (isAnimatingScroll) return;

    const midY = window.innerHeight * 0.48;
    let bestCh = activeChapter;
    for (const sec of chapters) {
      const rect = sec.getBoundingClientRect();
      if (rect.top <= midY && rect.bottom >= midY * 0.4) {
        bestCh = Number(sec.dataset.chapter);
      }
    }
    if (bestCh !== activeChapter) applyChapter(bestCh);
  }

  window.addEventListener("scroll", onScroll, { passive: true });
  applyChapter(0);
  onScroll();

  if (motion && motion.animate && motion.inView) {
    motion.animate(
      ".hero-top",
      { opacity: [0, 1], y: [24, 0] },
      { duration: 0.9, easing: [0.22, 1, 0.36, 1] }
    );
    document.querySelectorAll(".beat-column, .sandbox-top, .editorial-header").forEach((el) => {
      motion.inView(
        el,
        () => {
          motion.animate(
            el,
            { opacity: [0.25, 1], y: [22, 0] },
            { duration: 0.7, easing: [0.22, 1, 0.36, 1] }
          );
        },
        { amount: "some" }
      );
    });
  }

  // --- Chapter 4: Contrastive Subtraction Toggle ---
  const btnSub = document.getElementById("btn-subtract");
  let isSubtracted = false;

  function updateSubtractButton() {
    if (!btnSub) return;
    btnSub.innerHTML = isSubtracted ? T().btn_sub_off : T().btn_sub_on;
  }

  if (btnSub) {
    btnSub.addEventListener("click", () => {
      isSubtracted = !isSubtracted;
      stage.setExtracted(isSubtracted);
      updateSubtractButton();
    });
  }

  // --- Chapter 5: Interactive 3D Physics Sandbox ---
  const PREF_META = {
    concise: { layer: 22, defaultAlpha: 1.5, zeroRef: { joint: 0.25, task: 1.0 } },
    structured: { layer: 24, defaultAlpha: 1.0, zeroRef: { joint: 0.375, task: 0.575 } },
    expand_acronyms: { layer: 20, defaultAlpha: 1.5, zeroRef: { joint: 0.475, task: 0.9 } },
    combine: { layer: 22, defaultAlpha: 1.5, zeroRef: { joint: 0.083, task: 0.75 } },
  };

  let sbPref = "concise";
  let sbAlpha = 1.5;

  const prefBtns = document.querySelectorAll(".pref-btn");
  const sbTitle = document.getElementById("sandbox-title");
  const sbSlider = document.getElementById("sb-alpha-slider");
  const sbAlphaLabel = document.getElementById("sb-alpha-label");
  const sbJoint = document.getElementById("sb-joint");
  const sbTask = document.getElementById("sb-task");
  const sbNarration = document.getElementById("sandbox-narration");
  const sbSample = document.getElementById("sandbox-sample");

  function updateSandbox() {
    prefBtns.forEach((b) => b.classList.toggle("active", b.dataset.pref === sbPref));
    const meta = PREF_META[sbPref];
    const copy = T().sandbox[sbPref];
    if (sbTitle) sbTitle.textContent = sbAlpha === 0 ? T().sb_zero_title : copy.title;
    if (sbAlphaLabel) sbAlphaLabel.textContent = `α = ${sbAlpha.toFixed(2)}`;

    let joint = meta.zeroRef.joint;
    let task = meta.zeroRef.task;

    if (sbAlpha === 0) {
      joint = meta.zeroRef.joint;
      task = meta.zeroRef.task;
    } else if (sbPref === "combine") {
      const t = Math.min(1, sbAlpha / 1.5);
      joint = 0.083;
      task = 0.75 - t * (0.75 - 0.542);
    } else {
      const rec = DATA.tuning_sweep.find(
        (r) =>
          r.preference === sbPref &&
          Number(r.layer) === meta.layer &&
          Math.abs(Number(r.alpha) - sbAlpha) < 0.01
      );
      if (rec) {
        joint = rec.joint_success;
        task = rec.task_correctness;
      }
    }

    if (sbJoint) {
      sbJoint.textContent = `${(joint * 100).toFixed(1)}%`;
      sbJoint.className = "v " + (sbPref === "combine" || joint < 0.5 ? "warn" : "accent");
    }
    if (sbTask) {
      sbTask.textContent = `${(task * 100).toFixed(0)}%`;
      sbTask.className = "v " + (task < 0.75 ? "warn" : "");
    }
    if (sbNarration) {
      sbNarration.textContent = sbAlpha === 0 ? T().sb_zero_narration : copy.narration;
    }
    if (sbSample) {
      const txt = sbAlpha === 0 ? copy.sampleAtZero : copy.sampleAtSteer;
      const lw = T().layer_word;
      sbSample.innerHTML = `${escapeHtml(txt)}<code>${lw} ${meta.layer}${sbPref === "combine" ? ` + ${lw} 24` : ""} &bull; α = ${sbAlpha.toFixed(2)} &bull; Qwen/Qwen3-8B (bf16)</code>`;
    }

    stage.setSandbox({ pref: sbPref, layer: meta.layer, alpha: sbAlpha });
  }

  prefBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      sbPref = btn.dataset.pref;
      sbAlpha = PREF_META[sbPref].defaultAlpha;
      if (sbSlider) sbSlider.value = String(sbAlpha);
      updateSandbox();
    });
  });

  if (sbSlider) {
    sbSlider.addEventListener("input", () => {
      sbAlpha = Number(sbSlider.value);
      updateSandbox();
    });
  }

  // --- Chapter 6: Borderless Editorial Chart ---
  const t1 = DATA.track1_single_summary.methods;
  const t1m = DATA.track1_multi_summary.methods;
  const t2 = DATA.track2_e2e_summary.generation_summary.methods;

  const METHOD_COLORS = {
    selective_text: "#1d4ed8",
    hybrid: "#1e7a5f",
    full_profile: "#525b6e",
    steering: "#c9522b",
    baseline: "#9aa3b2",
  };
  const METHOD_KEYS = ["selective_text", "hybrid", "full_profile", "steering", "baseline"];

  const edTabs = document.querySelectorAll(".ed-tab");
  const edCaption = document.getElementById("ed-caption");
  const edBars = document.getElementById("ed-bars");
  let activeEdView = "single";

  function renderEditorialChart(key) {
    activeEdView = key;
    edTabs.forEach((t) => t.classList.toggle("active", t.dataset.edView === key));
    if (!edBars) return;
    if (edCaption) edCaption.textContent = T().edCaptions[key];

    const rows = METHOD_KEYS.map((mk) => {
      let val = 0;
      let meta = "";
      if (key === "single") {
        val = t1[mk].joint_success.rate;
        meta = `${t1[mk].tokens.mean_input_tokens.toFixed(0)} ${T().in_tok} tok`;
      } else if (key === "concise") {
        val = t1[mk].by_preference.concise.joint_success.rate;
        meta = `${(t1[mk].by_preference.concise.task_correctness.rate * 100).toFixed(0)}% acc`;
      } else if (key === "ood") {
        val = t1[mk].transfer.unseen_ood_task_family.rate;
        meta = `${(t1[mk].transfer.transfer_gap_ood_minus_seen * 100).toFixed(1)} pp`;
      } else if (key === "multi") {
        val = t1m[mk].joint_success.rate;
        meta = `${(t1m[mk].task_correctness.rate * 100).toFixed(0)}% acc`;
      } else {
        val = t2[mk].joint_success.rate;
        meta = `${t2[mk].tokens.mean_input_tokens.toFixed(0)} ${T().in_tok} tok`;
      }
      return { key: mk, label: T().methods[mk], color: METHOD_COLORS[mk], val, meta };
    }).sort((a, b) => b.val - a.val);

    edBars.innerHTML = rows
      .map(
        (r) => `
      <div class="ed-bar-row">
        <div class="ed-bar-name">${escapeHtml(r.label)}</div>
        <div class="ed-bar-track">
          <div class="ed-bar-fill" style="width:${Math.max(4, r.val * 100).toFixed(1)}%;background:${r.color}"></div>
        </div>
        <div class="ed-bar-val">${(r.val * 100).toFixed(1)}%<span>${escapeHtml(r.meta)}</span></div>
      </div>`
      )
      .join("");
  }

  edTabs.forEach((t) => t.addEventListener("click", () => renderEditorialChart(t.dataset.edView)));

  // --- Chapter 6: Borderless Real Qwen3-8B Multi-Session Replay ---
  const rScenarioTabs = document.getElementById("replay-scenario-tabs");
  const rSessions = document.getElementById("replay-sessions");
  const rUtterance = document.getElementById("replay-utterance");
  const rCompare = document.getElementById("replay-compare");
  const rExtra = document.getElementById("replay-extra");

  const sids = Object.keys(DATA.scenarios);
  let curSid = sids[0];
  let curTidx = 1;
  let leftM = "selective_text";
  let rightM = "steering";

  function cleanUser(raw) {
    if (/^alice/i.test(raw)) return "Alice";
    if (/^bob/i.test(raw)) return "Bob";
    return T().user_a;
  }

  function markAcronyms(text, turn) {
    let safe = escapeHtml(text);
    for (const spec of turn.target_acronyms || []) {
      for (const exp of spec.accepted_expansions || []) {
        const re = new RegExp(`(${exp.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "gi");
        safe = safe.replace(re, "<mark>$1</mark>");
      }
    }
    return safe;
  }

  function renderSplitColumn(methodKey, exId, turn, slot) {
    const gen = DATA.generations.find((g) => g.example_id === exId && g.method === methodKey);
    const ev = DATA.evaluations.find((e) => e.example_id === exId && e.method === methodKey);
    if (!gen || !ev) return "";

    const wc = (gen.response_text || "").trim().split(/\s+/).filter(Boolean).length;
    const isIsolated =
      turn.expected_active_preferences.length === 0 &&
      gen.applied_preferences_text.length === 0 &&
      gen.applied_preferences_steered.length === 0;

    const vClass = ev.joint_success || isIsolated ? "pass" : "fail";
    const vText = ev.joint_success
      ? T().verdict_pass
      : isIsolated
      ? T().verdict_isolated
      : T().verdict_fail;

    const mech = gen.applied_preferences_steered.length
      ? `${T().mech_vec}: ${gen.applied_preferences_steered.map((p) => `${p}@L${gen.steering_layers[p]}`).join(", ")}`
      : gen.applied_preferences_text.length
      ? `${T().mech_prompt}: ${gen.applied_preferences_text.join(", ")}`
      : T().mech_none;

    if (!slot) {
      return `
        <div class="extra-method-row">
          <div class="split-col-head">
            <strong style="font-size:14px;color:var(--ink)">${escapeHtml(T().methods[methodKey])}</strong>
            <span class="verdict ${vClass}">${vText}</span>
          </div>
          <div class="reply-prose">${markAcronyms(gen.response_text, turn)}</div>
          <div class="reply-foot">
            <span>${escapeHtml(mech)}</span>
            <span>${gen.input_tokens} ${T().in_tok} &middot; ${wc} ${T().words_unit} &middot; ${gen.ttft_ms.toFixed(0)} ms</span>
          </div>
        </div>`;
    }

    const pillsHtml = ["baseline", "full_profile", "selective_text", "steering", "hybrid"]
      .map(
        (k) =>
          `<button class="m-pill ${k === methodKey ? "active" : ""}" data-slot="${slot}" data-method="${k}">${escapeHtml(T().methods[k])}</button>`
      )
      .join("");

    return `
      <div class="split-col">
        <div class="split-col-head">
          <div class="method-tabs">${pillsHtml}</div>
          <span class="verdict ${vClass}">${vText}</span>
        </div>
        <div class="reply-prose">${markAcronyms(gen.response_text, turn)}</div>
        <div class="reply-foot">
          <span>${escapeHtml(mech)}</span>
          <span>${gen.input_tokens} ${T().in_tok} &middot; ${wc} ${T().words_unit} &middot; ${gen.ttft_ms.toFixed(0)} ms</span>
        </div>
      </div>`;
  }

  function renderReplay() {
    const sc = DATA.scenarios[curSid];
    if (!sc || !rScenarioTabs || !rSessions || !rUtterance || !rCompare) return;

    rScenarioTabs.innerHTML = sids
      .map(
        (id) =>
          `<button class="sc-pill ${id === curSid ? "active" : ""}" data-sid="${id}">${escapeHtml(T().scenarios[id] || id)}</button>`
      )
      .join("");
    rScenarioTabs.querySelectorAll(".sc-pill").forEach((btn) =>
      btn.addEventListener("click", () => {
        curSid = btn.dataset.sid;
        const nextSc = DATA.scenarios[curSid];
        const firstTask = nextSc.turns.findIndex((t) => t.is_task_turn);
        curTidx = firstTask >= 0 ? firstTask : 0;
        renderReplay();
      })
    );

    rSessions.innerHTML = sc.turns
      .map(
        (t, idx) =>
          `<button class="s-step ${idx === curTidx ? "active" : ""}" data-tidx="${idx}">S${t.session_index} · ${escapeHtml(cleanUser(t.user_id))}</button>`
      )
      .join("");
    rSessions.querySelectorAll(".s-step").forEach((b) =>
      b.addEventListener("click", () => {
        curTidx = Number(b.dataset.tidx);
        renderReplay();
      })
    );

    const turn = sc.turns[curTidx];
    const trace = DATA.traces.find(
      (tr) =>
        tr.scenario_id === curSid &&
        tr.session_index === turn.session_index &&
        tr.method === "baseline"
    );

    const stored = trace && trace.stored_active.length ? trace.stored_active.join(", ") : T().empty_word;
    const resolved = trace && trace.resolved_active.length ? trace.resolved_active.join(", ") : T().none_word;
    const suppressed = trace && trace.suppressed.length ? trace.suppressed.join(", ") : "";

    rUtterance.innerHTML = `
      <div class="chapter-num" style="margin-bottom:4px">${T().session_word} ${turn.session_index} &bull; ${escapeHtml(cleanUser(turn.user_id))} &bull; ${escapeHtml(turn.task_family.replace("_", " "))}</div>
      <div class="utterance-text">&ldquo;${escapeHtml(turn.utterance)}&rdquo;</div>
      <div class="trace-meta">
        <span>${T().extractor_lbl} <strong>${escapeHtml(trace ? trace.predicted_class : "n/a")}</strong></span>
        <span>${T().stored_lbl} <strong>${escapeHtml(stored)}</strong></span>
        <span>${T().active_lbl} <strong class="copper">${escapeHtml(resolved)}</strong></span>
        ${suppressed ? `<span>${T().suppressed_lbl} <strong class="copper">${escapeHtml(suppressed)}</strong></span>` : ""}
      </div>
    `;

    if (!turn.is_task_turn) {
      rCompare.innerHTML = `<div style="grid-column:1/-1;font-size:15px;color:var(--ink-2);padding:12px 0">
        ${T().state_only_msg(turn.session_index + 1)}
      </div>`;
      if (rExtra) rExtra.innerHTML = "";
      return;
    }

    const exId = `${curSid}__s${turn.session_index}`;
    rCompare.innerHTML =
      renderSplitColumn(leftM, exId, turn, "left") +
      renderSplitColumn(rightM, exId, turn, "right");

    rCompare.querySelectorAll(".m-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (btn.dataset.slot === "left") leftM = btn.dataset.method;
        else rightM = btn.dataset.method;
        renderReplay();
      });
    });

    if (rExtra) {
      const rest = ["baseline", "full_profile", "selective_text", "steering", "hybrid"].filter(
        (k) => k !== leftM && k !== rightM
      );
      rExtra.innerHTML = `<div class="extra-methods-stack">
        ${rest.map((k) => renderSplitColumn(k, exId, turn, null)).join("")}
      </div>`;
    }
  }

  // --- Global Language Switcher (EN / TR) ---
  const langBtns = document.querySelectorAll(".lang-btn");

  function setLanguage(nextLang) {
    lang = nextLang === "tr" ? "tr" : "en";
    document.documentElement.lang = lang;
    document.title = T().page_title;
    try {
      localStorage.setItem("bpm_lang", lang);
    } catch (_) {}

    langBtns.forEach((b) => b.classList.toggle("active", b.dataset.lang === lang));

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const val = T()[el.dataset.i18n];
      if (typeof val === "string") el.textContent = val;
    });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => {
      const val = T()[el.dataset.i18nHtml];
      if (typeof val === "string") el.innerHTML = val;
    });

    updateSubtractButton();
    updateSandbox();
    renderEditorialChart(activeEdView);
    renderReplay();
  }

  langBtns.forEach((btn) => btn.addEventListener("click", () => setLanguage(btn.dataset.lang)));
  setLanguage(lang);
}

function escapeHtml(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}
