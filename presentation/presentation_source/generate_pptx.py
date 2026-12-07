from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    
    # Colors
    PORCELAIN = RGBColor(245, 244, 240)
    GRAPHITE = RGBColor(51, 51, 51)
    OLIVE = RGBColor(91, 97, 82)
    WHITE = RGBColor(255, 255, 255)

    def set_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_title_slide(prs, title_text, subtitle_text):
        slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(slide_layout)
        set_background(slide, PORCELAIN)
        
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = title_text
        subtitle.text = subtitle_text
        
        # Style Title
        title.text_frame.paragraphs[0].font.color.rgb = GRAPHITE
        title.text_frame.paragraphs[0].font.size = Pt(44)
        title.text_frame.paragraphs[0].font.bold = True
        
        # Style Subtitle
        subtitle.text_frame.paragraphs[0].font.color.rgb = OLIVE
        subtitle.text_frame.paragraphs[0].font.size = Pt(24)
        
        # Add footer-like info
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(1))
        tf = txBox.text_frame
        p = tf.add_paragraph()
        p.text = "Université Abdelmalek Essaâdi | EST Tétouan | 2026-2027"
        p.font.size = Pt(14)
        p.font.color.rgb = GRAPHITE
        p.alignment = PP_ALIGN.CENTER

    def add_content_slide(prs, title_text, bullet_points):
        slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(slide_layout)
        set_background(slide, PORCELAIN)
        
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = GRAPHITE
        title.text_frame.paragraphs[0].font.bold = True
        
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        tf.clear()
        
        for point in bullet_points:
            p = tf.add_paragraph()
            p.text = point
            p.font.color.rgb = GRAPHITE
            p.font.size = Pt(20)
            p.space_after = Pt(10)
            p.level = 0 if not point.startswith("  ") else 1
            if point.startswith("  "):
                p.text = point.strip()

    # 01 - Page de Garde
    add_title_slide(prs, "Dictionnaire & Traducteur", 
                    "Application Web Multilingue avec Expérience 3D Interactive\n\nFilière : Intelligence Artificielle\nCours : Techniques du Web et Architectures Distribuées")

    # 02 - Plan
    add_content_slide(prs, "Plan de Présentation", [
        "1. Contexte et Problématique",
        "2. Objectifs du Projet",
        "3. Fonctionnalités Principales",
        "4. Architecture du Système",
        "5. Technologies Utilisées",
        "6. Expérience Utilisateur & Design",
        "7. Focus : Dictionnaire & Traducteur",
        "8. Persistance et Fonctionnement",
        "9. Tests et Résultats",
        "10. Conclusion et Perspectives"
    ])

    # 03 - Contexte
    add_content_slide(prs, "Contexte et Problématique", [
        "Besoin d'outils linguistiques unifiés et performants.",
        "Problématique : Fragmentation des services (Dico vs Trad).",
        "Interface souvent austère et peu interactive dans les outils classiques.",
        "Motivation : Offrir une expérience moderne, académique et fluide."
    ])

    # 04 - Objectifs
    add_content_slide(prs, "Objectifs du Projet", [
        "Unification : Regrouper lexicographie et traduction.",
        "Multi-langues : Support complet du FR, EN, AR (RTL) et ES.",
        "Performance : Utilisation de technologies asynchrones (FastAPI).",
        "Innovation : Navigation via une sculpture 3D interactive."
    ])

    # 05 - Fonctionnalités
    add_content_slide(prs, "Fonctionnalités Principales", [
        "Dictionnaire : Définitions riches, phonétique, et exemples.",
        "Traducteur : Détection automatique et support jusqu'à 5000 caractères.",
        "Support RTL : Alignement dynamique pour la langue Arabe.",
        "Persistance : Historique et favoris via LocalStorage."
    ])

    # 06 - Architecture
    add_content_slide(prs, "Architecture Générale", [
        "Architecture Client-Serveur découplée.",
        "Frontend : React SPA (Vite + TypeScript).",
        "Backend : FastAPI (Python) comme passerelle API.",
        "Services Externes : LibreTranslate et FreeDictionaryAPI."
    ])

    # 07 - Technologies
    add_content_slide(prs, "Technologies Utilisées", [
        "Frontend : React, TypeScript, Vite, Tailwind CSS.",
        "Backend : Python, FastAPI, Httpx.",
        "3D : Three.js, React Three Fiber.",
        "Développement : Node.js, Pip, Uvicorn."
    ])

    # 08 - Design & UX
    add_content_slide(prs, "Interface et Expérience Utilisateur", [
        "Design System : 'Porcelain & Graphite' (Clarté et élégance).",
        "Navigation : Barre latérale responsive et intuitive.",
        "Astrolabe 3D : Navigation linguistique immersive.",
        "Accessibilité : Support Reduced Motion et fallbacks."
    ])

    # 09 - Dictionnaire
    add_content_slide(prs, "Module Dictionnaire", [
        "Source : FreeDictionaryAPI v1.",
        "Données : Définitions, catégories grammaticales, audio.",
        "Normalisation : Transformation des données brutes par le Backend.",
        "Attribution : Respect des licences Wiktionary CC BY-SA 4.0."
    ])

    # 10 - Traducteur
    add_content_slide(prs, "Module Traducteur", [
        "Moteur : LibreTranslate (Instance auto-hébergée ou distante).",
        "Détection : Identification automatique de la langue source.",
        "Ergonomie : Inversion des langues et copie rapide.",
        "Support RTL : Interface inversée pour l'Arabe."
    ])

    # 11 - Persistance
    add_content_slide(prs, "Historique et Favoris", [
        "Technologie : Utilisation exclusive du LocalStorage.",
        "Avantages : Confidentialité, rapidité et mode hors ligne partiel.",
        "Fonctionnement : Stockage JSON des recherches et traductions sauvées."
    ])

    # 12 - Flux Technique
    add_content_slide(prs, "Fonctionnement Technique", [
        "1. Interaction utilisateur sur le Frontend.",
        "2. Requête Fetch vers l'API FastAPI.",
        "3. Traitement asynchrone et appel aux services tiers.",
        "4. Réponse structurée et mise à jour de l'état React."
    ])

    # 13 - Tests et Limites
    add_content_slide(prs, "Tests, Résultats et Limites", [
        "Backend : Tests unitaires avec Pytest (Routes et Clients).",
        "Frontend : Linting (ESLint) et Static Typing (TS).",
        "Limites : Dépendance Internet, quotas des APIs tierces.",
        "Validation : 100% des routes fonctionnelles en environnement local."
    ])

    # 14 - Conclusion
    add_content_slide(prs, "Conclusion et Perspectives", [
        "Réalisation d'une application robuste et esthétique.",
        "Acquisitions : FastAPI, Architecture distribuée, Intégration 3D.",
        "Perspectives : TTS avancé, synchronisation Cloud, nouvelles langues.",
        "",
        "MERCI POUR VOTRE ATTENTION."
    ])

    prs.save('presentation/Presentation_Dictionnaire_Traducteur.pptx')
    print("Presentation generated successfully with 14 slides!")

if __name__ == '__main__':
    create_presentation()
