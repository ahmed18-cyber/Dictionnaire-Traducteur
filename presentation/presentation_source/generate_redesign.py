import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    PORCELAIN = RGBColor(245, 244, 240)
    GRAPHITE  = RGBColor(32, 33, 30)
    OLIVE     = RGBColor(91, 97, 82)
    CREAM     = RGBColor(234, 232, 225)
    WHITE     = RGBColor(255, 255, 255)
    MUTED_GRAY = RGBColor(110, 110, 105)
    BORDER_COLOR = RGBColor(215, 212, 202)

    assets_dir = os.path.join('presentation', 'presentation_assets')
    img_landing = os.path.join(assets_dir, 'screenshot_landing.png')
    img_dict = os.path.join(assets_dir, 'screenshot_dictionary.png')
    img_dict_res = os.path.join(assets_dir, 'screenshot_dictionary_result.png')
    img_trans = os.path.join(assets_dir, 'screenshot_translator.png')

    def set_bg(slide, color=PORCELAIN):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_header(slide, number_str, category_str, title_str, dark=False):
        tb_meta = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_meta = tb_meta.text_frame
        tf_meta.word_wrap = True
        p_meta = tf_meta.paragraphs[0]
        p_meta.text = f'{number_str} — {category_str.upper()}'
        p_meta.font.size = Pt(10)
        p_meta.font.bold = True
        p_meta.font.color.rgb = OLIVE

        tb_title = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.7))
        tf_title = tb_title.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_str
        p_title.font.size = Pt(26)
        p_title.font.bold = True
        p_title.font.color.rgb = WHITE if dark else GRAPHITE

    def add_card(slide, left, top, width, height, bg_color=WHITE, border_color=BORDER_COLOR):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
        return shape

    # SLIDE 01 — COVER
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1, GRAPHITE)
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(0.8), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = OLIVE
    bar.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.5), Inches(3.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = 'EDITION ACADEMIQUE • ARCHITECTURES DISTRIBUEES'
    p0.font.size = Pt(11)
    p0.font.bold = True
    p0.font.color.rgb = OLIVE
    p0.space_after = Pt(20)

    p1 = tf.add_paragraph()
    p1.text = 'DICTIONNAIRE & TRADUCTEUR'
    p1.font.size = Pt(46)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_after = Pt(14)

    p2 = tf.add_paragraph()
    p2.text = 'Application Web Multilingue avec Astrolabe Linguistique 3D & Passerelle API FastAPI'
    p2.font.size = Pt(18)
    p2.font.color.rgb = CREAM

    add_card(s1, Inches(0.8), Inches(5.2), Inches(11.733), Inches(1.5), bg_color=RGBColor(42, 44, 40), border_color=OLIVE)
    tb_meta = s1.shapes.add_textbox(Inches(1.1), Inches(5.4), Inches(11.133), Inches(1.1))
    tf_m = tb_meta.text_frame
    tf_m.word_wrap = True
    pm1 = tf_m.paragraphs[0]
    pm1.text = 'INSTITUTION : Universite Abdelmalek Essaadi — Ecole Superieure de Technologie de Tetouan'
    pm1.font.size = Pt(12)
    pm1.font.color.rgb = CREAM
    pm1.space_after = Pt(6)
    pm2 = tf_m.add_paragraph()
    pm2.text = 'FILIERE : Intelligence Artificielle (S3)   |   MODULE : Techniques du Web et Architectures Distribuees'
    pm2.font.size = Pt(12)
    pm2.font.color.rgb = CREAM
    pm2.space_after = Pt(6)
    pm3 = tf_m.add_paragraph()
    pm3.text = 'ETUDIANTS : [Nom de l\'etudiant]   |   PROFESSEUR : [Nom du professeur]   |   ANNEE : 2026-2027'
    pm3.font.size = Pt(12)
    pm3.font.bold = True
    pm3.font.color.rgb = WHITE

    # SLIDE 02 — THE VISION
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2, PORCELAIN)
    add_header(s2, '02', 'Vision du Produit', 'Sculpter la Langue avec Precision & Immersion')
    add_card(s2, Inches(0.8), Inches(1.6), Inches(11.733), Inches(2.2), bg_color=CREAM, border_color=BORDER_COLOR)
    tb_q = s2.shapes.add_textbox(Inches(1.1), Inches(1.8), Inches(11.133), Inches(1.8))
    tf_q = tb_q.text_frame
    tf_q.word_wrap = True
    pq = tf_q.paragraphs[0]
    pq.text = '« Elever l\'outil lexicographique et de traduction au rang d\'une experience numerique editoriale, associant rigueur architecturale asynchrone et interaction 3D fluide. »'
    pq.font.size = Pt(20)
    pq.font.bold = True
    pq.font.color.rgb = GRAPHITE

    pillars = [
        ('01. Rigueur Lexicale', 'Acces direct aux definitions, phonetique IPA, formes flechies et citations Wiktionary normalisees sans degradation.'),
        ('02. Moteur Polyglotte', 'Integration fluide de LibreTranslate pour des traductions directes FR, EN, AR (RTL) et ES avec detection automatique.'),
        ('03. Esthetique Porcelain', 'Un design minimaliste inspire des editeurs haut de gamme avec navigation immersive par astrolabe 3D interactif.')
    ]
    for i, (p_title, p_desc) in enumerate(pillars):
        x = Inches(0.8 + i * 4.0)
        add_card(s2, x, Inches(4.1), Inches(3.733), Inches(2.7))
        tb_p = s2.shapes.add_textbox(x + Inches(0.2), Inches(4.3), Inches(3.333), Inches(2.3))
        tf_p = tb_p.text_frame
        tf_p.word_wrap = True
        p_t = tf_p.paragraphs[0]
        p_t.text = p_title
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = OLIVE
        p_t.space_after = Pt(10)
        p_d = tf_p.add_paragraph()
        p_d.text = p_desc
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = GRAPHITE

    # SLIDE 03 — THE PROBLEM
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3, PORCELAIN)
    add_header(s3, '03', 'Analyse de l\'Existant', 'La Fragmentation des Outils Linguistiques Classiques')
    probs = [
        ('01 / Rupture d\'Experience', 'L\'utilisateur doit alterner constamment entre un dictionnaire lexicographique et un traducteur automatique distant.'),
        ('02 / Cles API & Securite Exposees', 'Beaucoup d\'applications front-end appellent directement des API tierces en exposant leurs cles d\'API et jetons d\'acces.'),
        ('03 / Interfaces Austeres & Inadaptees', 'Absence de prise en charge native du sens de lecture Arabe (RTL), interfaces denses et surcharge publicitaire.'),
        ('04 / Absence de Persistance Legere', 'Perte de l\'historique et des favoris des le rafraichissement sans l\'alourdissement d\'un compte utilisateur obligatoire.')
    ]
    for i, (title, desc) in enumerate(probs):
        row = i // 2
        col = i % 2
        x = Inches(0.8 + col * 6.0)
        y = Inches(1.6 + row * 2.7)
        add_card(s3, x, y, Inches(5.733), Inches(2.4))
        tb_box = s3.shapes.add_textbox(x + Inches(0.3), y + Inches(0.3), Inches(5.133), Inches(1.8))
        tf_b = tb_box.text_frame
        tf_b.word_wrap = True
        pt = tf_b.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = OLIVE
        pt.space_after = Pt(10)
        pd = tf_b.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(13)
        pd.font.color.rgb = GRAPHITE

    # SLIDE 04 — THE SOLUTION
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4, PORCELAIN)
    add_header(s4, '04', 'La Solution', 'Une Plateforme Web Unifiee & Une Architecture Robuste')
    add_card(s4, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.3), bg_color=CREAM)
    tb_s = s4.shapes.add_textbox(Inches(1.1), Inches(1.9), Inches(5.1), Inches(4.7))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True
    ps1 = tf_s.paragraphs[0]
    ps1.text = 'ECOSYSTEME LINGUISTIQUE UNIFIE'
    ps1.font.size = Pt(14)
    ps1.font.bold = True
    ps1.font.color.rgb = OLIVE
    ps1.space_after = Pt(14)
    s_bullets = [
        'Passerelle API Centralisee (FastAPI) : Masque la complexite des services tiers et protege les cles d\'API cote serveur.',
        'Dictionnaire Structure : Agregation dynamique FreeDictionaryAPI v1 avec normalisation stricte Pydantic v2.',
        'Moteur de Traduction Asynchrone : Integration LibreTranslate / Argos Translate avec detection automatique.',
        'Support RTL Natif : Adaptabilite automatique du DOM et du CSS pour la langue arabe (dir=\'rtl\').',
        'Confidentialite & Rapidite : Persistance de l\'historique et favoris directement dans localStorage.'
    ]
    for b in s_bullets:
        pb = tf_s.add_paragraph()
        pb.text = '• ' + b
        pb.font.size = Pt(12)
        pb.font.color.rgb = GRAPHITE
        pb.space_after = Pt(10)
    if os.path.exists(img_landing):
        s4.shapes.add_picture(img_landing, Inches(6.8), Inches(1.6), width=Inches(5.733))
    else:
        add_card(s4, Inches(6.8), Inches(1.6), Inches(5.733), Inches(5.3))

    # SLIDE 05 — PRODUCT EXPERIENCE
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5, PORCELAIN)
    add_header(s5, '05', 'Experience Utilisateur', 'L\'Interface \'Porcelain\' & L\'Astrolabe Linguistique 3D')
    if os.path.exists(img_landing):
        s5.shapes.add_picture(img_landing, Inches(0.8), Inches(1.6), width=Inches(6.8))
    add_card(s5, Inches(7.9), Inches(1.6), Inches(4.633), Inches(5.3))
    tb_ux = s5.shapes.add_textbox(Inches(8.1), Inches(1.8), Inches(4.233), Inches(4.9))
    tf_ux = tb_ux.text_frame
    tf_ux.word_wrap = True
    pux1 = tf_ux.paragraphs[0]
    pux1.text = 'DESIGN SYSTEM & ERGONOMIE'
    pux1.font.size = Pt(14)
    pux1.font.bold = True
    pux1.font.color.rgb = OLIVE
    pux1.space_after = Pt(12)
    ux_features = [
        ('Palette Porcelain', 'Fond ivoire #F5F4F0, typographie graphite #20211E et nuances d\'olive #5B6152 pour un confort visuel optimal.'),
        ('Sculpture 3D Interactive', 'Composant Three.js / React Three Fiber reactif aux mouvements du pointeur et au choix de la langue.'),
        ('Navigation Responsive', 'Barre laterale retractable avec tiroir mobile et acces instantane aux 3 sections principales.'),
        ('Accessibilite Native', 'Gestion des preferences prefers-reduced-motion et repli statique elegant en cas d\'absence de WebGL.')
    ]
    for title, desc in ux_features:
        puxt = tf_ux.add_paragraph()
        puxt.text = title
        puxt.font.size = Pt(13)
        puxt.font.bold = True
        puxt.font.color.rgb = GRAPHITE
        puxd = tf_ux.add_paragraph()
        puxd.text = desc
        puxd.font.size = Pt(11)
        puxd.font.color.rgb = MUTED_GRAY
        puxd.space_after = Pt(8)

    # SLIDE 06 — SYSTEM ARCHITECTURE
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6, PORCELAIN)
    add_header(s6, '06', 'Architecture du Systeme', 'Decoupage Modulaire Client-Serveur & Passerelle API')
    add_card(s6, Inches(0.8), Inches(1.6), Inches(3.5), Inches(5.3), bg_color=WHITE)
    tb_f = s6.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(3.1), Inches(4.9))
    tf_f = tb_f.text_frame
    tf_f.word_wrap = True
    pf = tf_f.paragraphs[0]
    pf.text = 'FRONTEND (SPA React)'
    pf.font.size = Pt(15)
    pf.font.bold = True
    pf.font.color.rgb = OLIVE
    pf.space_after = Pt(10)
    for line in [
        '• React 18 + TypeScript + Vite',
        '• UI Porcelain & ASTROLABE 3D',
        '• Services API (apiClient fetch)',
        '• Gestionnaire d\'Etat React',
        '• Storage Utility (localStorage)',
        '• Adaptateur RTL (Arabe)'
    ]:
        p = tf_f.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = GRAPHITE
        p.space_after = Pt(6)

    arrow1 = s6.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(4.4), Inches(3.8), Inches(0.7), Inches(0.4))
    arrow1.fill.solid()
    arrow1.fill.fore_color.rgb = OLIVE
    arrow1.line.fill.background()

    add_card(s6, Inches(5.2), Inches(1.6), Inches(3.5), Inches(5.3), bg_color=CREAM)
    tb_b = s6.shapes.add_textbox(Inches(5.4), Inches(1.8), Inches(3.1), Inches(4.9))
    tf_b = tb_b.text_frame
    tf_b.word_wrap = True
    pb = tf_b.paragraphs[0]
    pb.text = 'BACKEND (FastAPI / ASGI)'
    pb.font.size = Pt(15)
    pb.font.bold = True
    pb.font.color.rgb = OLIVE
    pb.space_after = Pt(10)
    for line in [
        '• Application Factory (main.py)',
        '• Routeurs API (/api/v1/...)',
        '• Services Metier (service.py)',
        '• Clients Async httpx (client.py)',
        '• Schemas Pydantic v2',
        '• Gestion d\'Erreurs / Exceptions'
    ]:
        p = tf_b.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = GRAPHITE
        p.space_after = Pt(6)

    arrow2 = s6.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(8.8), Inches(3.8), Inches(0.7), Inches(0.4))
    arrow2.fill.solid()
    arrow2.fill.fore_color.rgb = OLIVE
    arrow2.line.fill.background()

    add_card(s6, Inches(9.6), Inches(1.6), Inches(2.933), Inches(5.3), bg_color=WHITE)
    tb_e = s6.shapes.add_textbox(Inches(9.8), Inches(1.8), Inches(2.533), Inches(4.9))
    tf_e = tb_e.text_frame
    tf_e.word_wrap = True
    pe = tf_e.paragraphs[0]
    pe.text = 'SERVICES DISTANTS'
    pe.font.size = Pt(15)
    pe.font.bold = True
    pe.font.color.rgb = OLIVE
    pe.space_after = Pt(10)
    for line in [
        'FreeDictionaryAPI v1',
        '• /entries/{lang}/{word}',
        '• CC BY-SA 4.0 Wiktionary',
        '',
        'LibreTranslate / Argos',
        '• /translate',
        '• /detect',
        '• /languages'
    ]:
        p = tf_e.add_paragraph()
        p.text = line
        p.font.size = Pt(11)
        p.font.color.rgb = GRAPHITE
        p.space_after = Pt(4)

    # SLIDE 07 — TECHNOLOGY ECOSYSTEM
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7, PORCELAIN)
    add_header(s7, '07', 'Ecosysteme Technique', 'Technologies Selectionnees & Responsabilites')
    techs = [
        ('React 18 & TypeScript', 'Frontend Single-Page', 'Securite des types de donnees, rendu reactif par composants et maintenabilite academique.'),
        ('Vite', 'Build Tool & Dev Server', 'HMR quasi instantane, bundling ESM ultra-rapide et gestion optimisee des assets 3D.'),
        ('Three.js & R3F', 'Rendu 3D Canvas', 'Integration d\'un astrolabe linguistique en WebGL avec gestion dynamique des gimbals et Reduced Motion.'),
        ('Python 3.11 & FastAPI', 'Backend Web Asynchrone', 'Performances ASGI elevees, validation automatique par Pydantic v2 et documentation OpenAPI (/docs).'),
        ('Httpx', 'Async HTTP Client', 'Appels asynchrones non-bloquants vers les API tierces avec gestion fine des timeouts et reessais.'),
        ('LibreTranslate & FreeDict', 'Moteurs Distants', 'Services specialises pour la lexicographie Wiktionary et la traduction neuronale open-source.')
    ]
    for i, (name, role, desc) in enumerate(techs):
        row = i // 3
        col = i % 3
        x = Inches(0.8 + col * 4.0)
        y = Inches(1.6 + row * 2.7)
        add_card(s7, x, y, Inches(3.733), Inches(2.4))
        tb_t = s7.shapes.add_textbox(x + Inches(0.2), y + Inches(0.2), Inches(3.333), Inches(2.0))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        pt1 = tf_t.paragraphs[0]
        pt1.text = name
        pt1.font.size = Pt(15)
        pt1.font.bold = True
        pt1.font.color.rgb = OLIVE
        pt2 = tf_t.add_paragraph()
        pt2.text = role.upper()
        pt2.font.size = Pt(9)
        pt2.font.bold = True
        pt2.font.color.rgb = MUTED_GRAY
        pt2.space_after = Pt(8)
        pt3 = tf_t.add_paragraph()
        pt3.text = desc
        pt3.font.size = Pt(11)
        pt3.font.color.rgb = GRAPHITE

    # SLIDE 08 — THE DICTIONARY ENGINE
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8, PORCELAIN)
    add_header(s8, '08', 'Module Dictionnaire', 'Recherche Lexicographique, Normalisation & Attributions')
    if os.path.exists(img_dict_res):
        s8.shapes.add_picture(img_dict_res, Inches(0.8), Inches(1.6), width=Inches(6.2))
    elif os.path.exists(img_dict):
        s8.shapes.add_picture(img_dict, Inches(0.8), Inches(1.6), width=Inches(6.2))
    add_card(s8, Inches(7.3), Inches(1.6), Inches(5.233), Inches(5.3))
    tb_d = s8.shapes.add_textbox(Inches(7.5), Inches(1.8), Inches(4.833), Inches(4.9))
    tf_d = tb_d.text_frame
    tf_d.word_wrap = True
    pd1 = tf_d.paragraphs[0]
    pd1.text = 'PIPELINE LEXICOGRAPHIQUE'
    pd1.font.size = Pt(14)
    pd1.font.bold = True
    pd1.font.color.rgb = OLIVE
    pd1.space_after = Pt(12)
    d_steps = [
        ('1. Validation Stricte des Entrees', 'Verification de la langue (fr, en, ar, es), de la longueur (<100 caracteres) et rejet des caracteres speciaux (service.py).'),
        ('2. Appel Asynchrone FreeDictionary', 'Appel de client.fetch_entries avec encodage de l\'URL et parametre translations=true.'),
        ('3. Normalisation par Pydantic', 'Filtrage des balises internes Wiktionary (table-tags), regroupement des prononciations IPA, exemples et synonymes.'),
        ('4. Attribution Wiktionary CC BY-SA 4.0', 'Conservation automatique de la licence de contenu et lien vers l\'article source original.')
    ]
    for title, desc in d_steps:
        pdt = tf_d.add_paragraph()
        pdt.text = title
        pdt.font.size = Pt(12)
        pdt.font.bold = True
        pdt.font.color.rgb = GRAPHITE
        pdd = tf_d.add_paragraph()
        pdd.text = desc
        pdd.font.size = Pt(10.5)
        pdd.font.color.rgb = MUTED_GRAY
        pdd.space_after = Pt(8)

    # SLIDE 09 — THE TRANSLATION ENGINE
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9, PORCELAIN)
    add_header(s9, '09', 'Module Traducteur', 'Traduction Neuronale LibreTranslate & Support RTL Arabe')
    if os.path.exists(img_trans):
        s9.shapes.add_picture(img_trans, Inches(0.8), Inches(1.6), width=Inches(6.2))
    add_card(s9, Inches(7.3), Inches(1.6), Inches(5.233), Inches(5.3))
    tb_tr = s9.shapes.add_textbox(Inches(7.5), Inches(1.8), Inches(4.833), Inches(4.9))
    tf_tr = tb_tr.text_frame
    tf_tr.word_wrap = True
    ptr1 = tf_tr.paragraphs[0]
    ptr1.text = 'FONCTIONNALITES DU TRADUCTEUR'
    ptr1.font.size = Pt(14)
    ptr1.font.bold = True
    ptr1.font.color.rgb = OLIVE
    ptr1.space_after = Pt(12)
    tr_steps = [
        ('Verification Dynamique des Paires', 'Interrogation prealable de /api/v1/translator/languages pour n\'afficher que les paires reellement disponibles sur le serveur.'),
        ('Detection Automatique (auto)', 'Detection de la langue source avec renvoi d\'un indice de confiance (confidence score) affiche a l\'utilisateur.'),
        ('Inversion Rapide des Langues', 'Bouton d\'inversion dynamique lorsque la paire reciproque est disponible.'),
        ('Support RTL Complet', 'Basculement automatique de l\'alignement du texte et de la direction (dir=\'rtl\') des que l\'arabe est selectionne.')
    ]
    for title, desc in tr_steps:
        ptrt = tf_tr.add_paragraph()
        ptrt.text = title
        ptrt.font.size = Pt(12)
        ptrt.font.bold = True
        ptrt.font.color.rgb = GRAPHITE
        ptrd = tf_tr.add_paragraph()
        ptrd.text = desc
        ptrd.font.size = Pt(10.5)
        ptrd.font.color.rgb = MUTED_GRAY
        ptrd.space_after = Pt(8)

    # SLIDE 10 — DATA & PERSISTENCE
    s10 = prs.slides.add_slide(blank_layout)
    set_bg(s10, PORCELAIN)
    add_header(s10, '10', 'Persistance Cote Client', 'Historique & Favoris Persistes dans localStorage')
    add_card(s10, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.3))
    tb_st = s10.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.3), Inches(4.9))
    tf_st = tb_st.text_frame
    tf_st.word_wrap = True
    pst1 = tf_st.paragraphs[0]
    pst1.text = 'STRATEGIE DE STOCKAGE LOCAL'
    pst1.font.size = Pt(14)
    pst1.font.bold = True
    pst1.font.color.rgb = OLIVE
    pst1.space_after = Pt(12)
    st_bullets = [
        ('Zero Base de Donnees Requise', 'Sauvegarde des recherches directement dans le navigateur de l\'utilisateur sans dependance SQL/NoSQL.'),
        ('Respect de la Vie Privee', 'Les requetes et traductions personnelles restent strictement confidentielles sur le client.'),
        ('Gestion du Quota & Exceptions', 'Encapsulation try/catch dans storage.ts pour gerer l\'epuisement du quota ou le mode de navigation privee.'),
        ('Dedoublonnage Intelligent', 'Mise a jour dynamique de l\'horodatage et limitation automatique a 20 elements recents.')
    ]
    for title, desc in st_bullets:
        pstt = tf_st.add_paragraph()
        pstt.text = '• ' + title
        pstt.font.size = Pt(12)
        pstt.font.bold = True
        pstt.font.color.rgb = GRAPHITE
        pstd = tf_st.add_paragraph()
        pstd.text = '   ' + desc
        pstd.font.size = Pt(11)
        pstd.font.color.rgb = MUTED_GRAY
        pstd.space_after = Pt(8)

    add_card(s10, Inches(6.8), Inches(1.6), Inches(5.733), Inches(5.3), bg_color=GRAPHITE)
    tb_code = s10.shapes.add_textbox(Inches(7.1), Inches(1.8), Inches(5.133), Inches(4.9))
    tf_code = tb_code.text_frame
    tf_code.word_wrap = True
    pc = tf_code.paragraphs[0]
    pc.text = 'STRUCTURE DES CLES LOCALSTORAGE'
    pc.font.size = Pt(13)
    pc.font.bold = True
    pc.font.color.rgb = OLIVE
    pc.space_after = Pt(14)
    code_text = '''// frontend/src/utils/storage.ts

const STORAGE_KEYS = {
  dictionaryHistory: 'dt_dictionary_history_v1',
  dictionaryFavorites: 'dt_dictionary_favorites_v1',
  translatorHistory: 'dt_translator_history_v1',
  translatorFavorites: 'dt_translator_favorites_v1',
} as const;

export function readStorageList<T>(key: string): T[] {
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? JSON.parse(raw) : [];
  } catch {
    return [];
  }
}'''
    p_code = tf_code.add_paragraph()
    p_code.text = code_text
    p_code.font.size = Pt(11)
    p_code.font.color.rgb = CREAM

    # SLIDE 11 — THE 3D EXPERIENCE
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11, PORCELAIN)
    add_header(s11, '11', 'Experience 3D', 'L\'Astrolabe Linguistique (Three.js & React Three Fiber)')
    cards_3d = [
        ('LinguaSculpture.tsx', 'Coeur Geometrique WebGL', 'Mesh icosaedre porcelain (#faf9f6) entoure d\'une cage polyedrique en fil de fer (#5b6152) et de 4 anneaux concentriques inclines.'),
        ('CanvasContainer.tsx', 'Lazy Loading & Fallback', 'Chargement differe via React.lazy et Suspense, verification prealable du contexte WebGL2 et detection de prefers-reduced-motion.'),
        ('Interactivite & Boucle Frame', 'Animation Reactive (useFrame)', 'Lissage par interpolation (lerp) des rotations selon la position du pointeur et acceleration de l\'anneau de la langue active.')
    ]
    for i, (title, sub, desc) in enumerate(cards_3d):
        x = Inches(0.8 + i * 4.0)
        add_card(s11, x, Inches(1.6), Inches(3.733), Inches(5.3))
        tb_3 = s11.shapes.add_textbox(x + Inches(0.2), Inches(1.8), Inches(3.333), Inches(4.9))
        tf_3 = tb_3.text_frame
        tf_3.word_wrap = True
        p3t = tf_3.paragraphs[0]
        p3t.text = title
        p3t.font.size = Pt(15)
        p3t.font.bold = True
        p3t.font.color.rgb = OLIVE
        p3s = tf_3.add_paragraph()
        p3s.text = sub.upper()
        p3s.font.size = Pt(9)
        p3s.font.bold = True
        p3s.font.color.rgb = MUTED_GRAY
        p3s.space_after = Pt(12)
        p3d = tf_3.add_paragraph()
        p3d.text = desc
        p3d.font.size = Pt(12)
        p3d.font.color.rgb = GRAPHITE

    # SLIDE 12 — UNDER THE HOOD
    s12 = prs.slides.add_slide(blank_layout)
    set_bg(s12, PORCELAIN)
    add_header(s12, '12', 'Fonctionnement Technique', 'Sequence Complete d\'une Requete de Traduction')
    seq_steps = [
        ('1. Action Frontend', 'L\'utilisateur clique sur \'Traduire\'. TranslatorPage valide la longueur du texte (1-5000 chars).'),
        ('2. Service Fetch', 'apiClient effectue un POST vers http://localhost:8000/api/v1/translator/translate avec le JSON payload.'),
        ('3. FastAPI Route', 'Le routeur translator/router.py receptionne la requete et injecte TranslatorService via Depends().'),
        ('4. Validation Backend', 'TranslatorService verifie la paire de langues autorisee et effectue la detection si source_language=\'auto\'.'),
        ('5. Client Async Httpx', 'LibreTranslateClient transmet la requete POST /translate vers le serveur LibreTranslate distant.'),
        ('6. Reponse & Storage', 'Le backend normalise le resultat, le renvoie au frontend qui met a jour l\'etat React et enregistre l\'historique.')
    ]
    for i, (title, desc) in enumerate(seq_steps):
        row = i // 2
        col = i % 2
        x = Inches(0.8 + col * 6.0)
        y = Inches(1.6 + row * 1.8)
        add_card(s12, x, y, Inches(5.733), Inches(1.6))
        tb_sq = s12.shapes.add_textbox(x + Inches(0.2), y + Inches(0.15), Inches(5.333), Inches(1.3))
        tf_sq = tb_sq.text_frame
        tf_sq.word_wrap = True
        psqt = tf_sq.paragraphs[0]
        psqt.text = title
        psqt.font.size = Pt(13)
        psqt.font.bold = True
        psqt.font.color.rgb = OLIVE
        psqd = tf_sq.add_paragraph()
        psqd.text = desc
        psqd.font.size = Pt(10.5)
        psqd.font.color.rgb = GRAPHITE

    # SLIDE 13 — TESTING & RESULTS
    s13 = prs.slides.add_slide(blank_layout)
    set_bg(s13, PORCELAIN)
    add_header(s13, '13', 'Validation & Tests', 'Strategie de Test Pytest, Typage Static & Limites')
    add_card(s13, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.3))
    tb_ts = s13.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(5.3), Inches(4.9))
    tf_ts = tb_ts.text_frame
    tf_ts.word_wrap = True
    pts1 = tf_ts.paragraphs[0]
    pts1.text = 'SUITE DE TESTS BACKEND (Pytest)'
    pts1.font.size = Pt(14)
    pts1.font.bold = True
    pts1.font.color.rgb = OLIVE
    pts1.space_after = Pt(10)
    test_bullets = [
        'Isolation par MockTransport : Les requetes vers FreeDictionaryAPI et LibreTranslate sont simulees avec httpx.MockTransport.',
        'test_dictionary.py : 14 cas de tests validant le filtrage des langues, le nettoyage des table-tags et la gestion des erreurs (404, 429, 500, 503, 504).',
        'test_translator.py : 11 cas de tests verifiant la detection automatique, l\'inversion des paires et la transmission de la cle API.',
        'Test de Sante (/health) : Validation de la sonde d\'etat et du prechauffage asynchrone au demarrage (warmup_translator).'
    ]
    for b in test_bullets:
        p = tf_ts.add_paragraph()
        p.text = '• ' + b
        p.font.size = Pt(11)
        p.font.color.rgb = GRAPHITE
        p.space_after = Pt(8)

    add_card(s13, Inches(6.8), Inches(1.6), Inches(5.733), Inches(5.3))
    tb_lim = s13.shapes.add_textbox(Inches(7.0), Inches(1.8), Inches(5.333), Inches(4.9))
    tf_lim = tb_lim.text_frame
    tf_lim.word_wrap = True
    plim1 = tf_lim.paragraphs[0]
    plim1.text = 'QUALITE FRONTEND & LIMITES DU SYSTEME'
    plim1.font.size = Pt(14)
    plim1.font.bold = True
    plim1.font.color.rgb = OLIVE
    plim1.space_after = Pt(10)
    lim_bullets = [
        'Verification TypeScript Stricte : Compilation avec npx tsc -b garantissant zero erreur de typage.',
        'Conformite ESLint : Validation du style de code et des regles React Hooks.',
        'Limite de Taille de Texte : Traduction plafonnee a 5 000 caracteres par requete.',
        'Dependance aux Services Distants : Necessite d\'une instance LibreTranslate active pour la traduction en direct.'
    ]
    for b in lim_bullets:
        p = tf_lim.add_paragraph()
        p.text = '• ' + b
        p.font.size = Pt(11)
        p.font.color.rgb = GRAPHITE
        p.space_after = Pt(8)

    # SLIDE 14 — CONCLUSION
    s14 = prs.slides.add_slide(blank_layout)
    set_bg(s14, GRAPHITE)
    tb_c = s14.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.733), Inches(3.2))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    pc0 = tf_c.paragraphs[0]
    pc0.text = '14 — CONCLUSION & PERSPECTIVES'
    pc0.font.size = Pt(11)
    pc0.font.bold = True
    pc0.font.color.rgb = OLIVE
    pc0.space_after = Pt(10)

    pc1 = tf_c.add_paragraph()
    pc1.text = 'Un Accomplissement Architectural & Produit'
    pc1.font.size = Pt(32)
    pc1.font.bold = True
    pc1.font.color.rgb = WHITE
    pc1.space_after = Pt(14)

    pc2 = tf_c.add_paragraph()
    pc2.text = 'Le projet reussit l\'union entre rigueur des architectures distribuees (FastAPI asynchrone), integration lexicographique/traduction marquee et innovation visuelle 3D.'
    pc2.font.size = Pt(14)
    pc2.font.color.rgb = CREAM

    add_card(s14, Inches(0.8), Inches(3.8), Inches(11.733), Inches(1.8), bg_color=RGBColor(42, 44, 40), border_color=OLIVE)
    tb_per = s14.shapes.add_textbox(Inches(1.1), Inches(4.0), Inches(11.133), Inches(1.4))
    tf_per = tb_per.text_frame
    tf_per.word_wrap = True
    pper_t = tf_per.paragraphs[0]
    pper_t.text = 'PERSPECTIVES D\'EVOLUTION FUTURES'
    pper_t.font.size = Pt(13)
    pper_t.font.bold = True
    pper_t.font.color.rgb = OLIVE
    pper_t.space_after = Pt(8)

    pper_d = tf_per.add_paragraph()
    pper_d.text = '1. Synthese Vocale (TTS) avancee pour l\'ecoute des definitions et traductions.   2. Cloud Sync via PostgreSQL pour la synchronisation multi-appareils.   3. Extension a d\'autres paires de langues regionales.'
    pper_d.font.size = Pt(12)
    pper_d.font.color.rgb = CREAM

    tb_th = s14.shapes.add_textbox(Inches(0.8), Inches(5.9), Inches(11.733), Inches(1.0))
    tf_th = tb_th.text_frame
    tf_th.word_wrap = True
    pth = tf_th.paragraphs[0]
    pth.text = 'MERCI POUR VOTRE ATTENTION'
    pth.font.size = Pt(28)
    pth.font.bold = True
    pth.font.color.rgb = WHITE
    pth.alignment = PP_ALIGN.CENTER

    output_path = os.path.join('presentation', 'Presentation_Dictionnaire_Traducteur.pptx')
    prs.save(output_path)
    print(f'Redesigned presentation saved successfully to {output_path}!')

if __name__ == '__main__':
    build_presentation()
