import streamlit as st
import json
from typing import Dict, Any
from models.profile_se_strict import ProfilSE, Uppdrag, Utbildning, Språk
from models.profile_en_strict import ProfileEN, Assignment, Education, Language

# Sidkonfiguration
st.set_page_config(
    page_title="Profil Generator",
    page_icon="👤",
    layout="wide"
)

# Språkhantering
def get_labels(language: str) -> Dict[str, str]:
    """Returnerar labels baserat på valt språk"""
    if language == "Svenska":
        return {
            "title": "👤 Profil Generator",
            "language_select": "Välj språk",
            "name": "Namn",
            "expertise": "Expertis",
            "email": "E-post",
            "phone": "Telefon",
            "slogan": "Slogan",
            "summary": "Sammanfattning",
            "location": "Ort",
            "add_assignment": "Lägg till uppdrag",
            "add_education": "Lägg till utbildning",
            "add_language": "Lägg till språk",
            "add_technology": "Lägg till teknologi",
            "add_method": "Lägg till metod",
            "add_tool": "Lägg till verktyg",
            "add_certification": "Lägg till certifiering",
            "generate_json": "Generera JSON",
            "download_json": "Ladda ner JSON",
            "clear_form": "Rensa formulär",
            "main_role": "Huvudroll",
            "client": "Kund",
            "period": "Period",
            "description": "Beskrivning",
            "other_roles": "Andra roller",
            "institution": "Institution",
            "focus": "Inriktning",
            "language_name": "Språk",
            "level": "Nivå",
            "technologies": "Teknologier",
            "methods": "Metoder",
            "tools": "Verktyg",
            "certifications": "Certifieringar",
            "educations": "Utbildning",
            "languages": "Språk",
            "assignments": "Uppdrag"
        }
    else:
        return {
            "title": "👤 Profile Generator",
            "language_select": "Select language",
            "name": "Name",
            "expertise": "Expertise",
            "email": "Email",
            "phone": "Phone",
            "slogan": "Slogan",
            "summary": "Summary",
            "location": "Location",
            "add_assignment": "Add assignment",
            "add_education": "Add education",
            "add_language": "Add language",
            "add_technology": "Add technology",
            "add_method": "Add method",
            "add_tool": "Add tool",
            "add_certification": "Add certification",
            "generate_json": "Generate JSON",
            "download_json": "Download JSON",
            "clear_form": "Clear form",
            "main_role": "Main role",
            "client": "Client",
            "period": "Period",
            "description": "Description",
            "other_roles": "Other roles",
            "institution": "Institution",
            "focus": "Focus",
            "language_name": "Language",
            "level": "Level",
            "technologies": "Technologies",
            "methods": "Methods",
            "tools": "Tools",
            "certifications": "Certifications",
            "educations": "Education",
            "languages": "Languages",
            "assignments": "Assignments"
        }

def render_swedish_form() -> Dict[str, Any]:
    """Rendera svenska formuläret"""
    labels = get_labels("Svenska")
    
    st.header("📝 Fyll i din profil")
    
    # Grundläggande information
    st.subheader("Grundinformation")
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input(labels["name"], key="se_name")
        email = st.text_input(labels["email"], key="se_email")
        phone = st.text_input(labels["phone"], key="se_phone")
        location = st.text_input(labels["location"], key="se_location")
    
    with col2:
        slogan = st.text_input(labels["slogan"], key="se_slogan")
        summary = st.text_area(labels["summary"], key="se_summary")
    
    # Expertis
    st.subheader(labels["expertise"])
    expertise_input = st.text_input("Lägg till expertisområde", key="se_expertise_input")
    if st.button("Lägg till", key="se_add_expertise"):
        if "se_expertise" not in st.session_state:
            st.session_state.se_expertise = []
        if expertise_input:
            st.session_state.se_expertise.append(expertise_input)
            st.rerun()
    
    if "se_expertise" in st.session_state and st.session_state.se_expertise:
        for i, exp in enumerate(st.session_state.se_expertise):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"• {exp}")
            with col2:
                if st.button("Ta bort", key=f"se_remove_expertise_{i}"):
                    st.session_state.se_expertise.pop(i)
                    st.rerun()
    
    # Uppdrag
    st.subheader(labels["assignments"])
    if "se_assignments" not in st.session_state:
        st.session_state.se_assignments = []
    
    for i, assignment in enumerate(st.session_state.se_assignments):
        with st.expander(f"Uppdrag {i+1}"):
            col1, col2 = st.columns(2)
            with col1:
                assignment["huvudroll"] = st.text_input("Huvudroll", value=assignment.get("huvudroll", ""), key=f"se_role_{i}")
                assignment["kund"] = st.text_input("Kund", value=assignment.get("kund", ""), key=f"se_client_{i}")
                assignment["period"] = st.text_input("Period", value=assignment.get("period", ""), key=f"se_period_{i}")
            with col2:
                assignment["beskrivning"] = st.text_area("Beskrivning", value=assignment.get("beskrivning", ""), key=f"se_desc_{i}")
                assignment["andra_roller"] = st.text_input("Andra roller (kommaseparerade)", value=",".join(assignment.get("andra_roller", [])), key=f"se_other_{i}")
            
            if st.button("Ta bort uppdrag", key=f"se_remove_assignment_{i}"):
                st.session_state.se_assignments.pop(i)
                st.rerun()
    
    if st.button("Lägg till uppdrag", key="se_add_assignment"):
        st.session_state.se_assignments.append({})
        st.rerun()
    
    # Valfria fält
    st.subheader("Valfria fält")
    
    # Teknologier
    tech_input = st.text_input("Lägg till teknologi", key="se_tech_input")
    if st.button("Lägg till", key="se_add_tech"):
        if "se_technologies" not in st.session_state:
            st.session_state.se_technologies = []
        if tech_input:
            st.session_state.se_technologies.append(tech_input)
            st.rerun()
    
    if "se_technologies" in st.session_state and st.session_state.se_technologies:
        st.write("Teknologier:", ", ".join(st.session_state.se_technologies))
    
    # Metoder
    method_input = st.text_input("Lägg till metod", key="se_method_input")
    if st.button("Lägg till", key="se_add_method"):
        if "se_methods" not in st.session_state:
            st.session_state.se_methods = []
        if method_input:
            st.session_state.se_methods.append(method_input)
            st.rerun()
    
    if "se_methods" in st.session_state and st.session_state.se_methods:
        st.write("Metoder:", ", ".join(st.session_state.se_methods))
    
    # Samla data
    data = {
        "namn": name,
        "expertis": st.session_state.get("se_expertise", []),
        "uppdrag": st.session_state.get("se_assignments", []),
        "epost": email,
        "telefon": phone,
        "slogan": slogan,
        "sammanfattning": summary,
        "ort": location,
        "teknologier": st.session_state.get("se_technologies", []),
        "metoder": st.session_state.get("se_methods", []),
        "verktyg": [],
        "certifieringar": [],
        "utbildning": [],
        "språklista": []
    }
    
    return data

def render_english_form() -> Dict[str, Any]:
    """Rendera engelska formuläret"""
    labels = get_labels("English")
    
    st.header("📝 Fill in your profile")
    
    # Basic information
    st.subheader("Basic Information")
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input(labels["name"], key="en_name")
        email = st.text_input(labels["email"], key="en_email")
        phone = st.text_input(labels["phone"], key="en_phone")
        location = st.text_input(labels["location"], key="en_location")
    
    with col2:
        slogan = st.text_input(labels["slogan"], key="en_slogan")
        summary = st.text_area(labels["summary"], key="en_summary")
    
    # Expertise
    st.subheader(labels["expertise"])
    expertise_input = st.text_input("Add expertise area", key="en_expertise_input")
    if st.button("Add", key="en_add_expertise"):
        if "en_expertise" not in st.session_state:
            st.session_state.en_expertise = []
        if expertise_input:
            st.session_state.en_expertise.append(expertise_input)
            st.rerun()
    
    if "en_expertise" in st.session_state and st.session_state.en_expertise:
        for i, exp in enumerate(st.session_state.en_expertise):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"• {exp}")
            with col2:
                if st.button("Remove", key=f"en_remove_expertise_{i}"):
                    st.session_state.en_expertise.pop(i)
                    st.rerun()
    
    # Assignments
    st.subheader(labels["assignments"])
    if "en_assignments" not in st.session_state:
        st.session_state.en_assignments = []
    
    for i, assignment in enumerate(st.session_state.en_assignments):
        with st.expander(f"Assignment {i+1}"):
            col1, col2 = st.columns(2)
            with col1:
                assignment["main_role"] = st.text_input("Main role", value=assignment.get("main_role", ""), key=f"en_role_{i}")
                assignment["client"] = st.text_input("Client", value=assignment.get("client", ""), key=f"en_client_{i}")
                assignment["period"] = st.text_input("Period", value=assignment.get("period", ""), key=f"en_period_{i}")
            with col2:
                assignment["description"] = st.text_area("Description", value=assignment.get("description", ""), key=f"en_desc_{i}")
                assignment["other_roles"] = st.text_input("Other roles (comma-separated)", value=",".join(assignment.get("other_roles", [])), key=f"en_other_{i}")
            
            if st.button("Remove assignment", key=f"en_remove_assignment_{i}"):
                st.session_state.en_assignments.pop(i)
                st.rerun()
    
    if st.button("Add assignment", key="en_add_assignment"):
        st.session_state.en_assignments.append({})
        st.rerun()
    
    # Optional fields
    st.subheader("Optional fields")
    
    # Technologies
    tech_input = st.text_input("Add technology", key="en_tech_input")
    if st.button("Add", key="en_add_tech"):
        if "en_technologies" not in st.session_state:
            st.session_state.en_technologies = []
        if tech_input:
            st.session_state.en_technologies.append(tech_input)
            st.rerun()
    
    if "en_technologies" in st.session_state and st.session_state.en_technologies:
        st.write("Technologies:", ", ".join(st.session_state.en_technologies))
    
    # Methods
    method_input = st.text_input("Add method", key="en_method_input")
    if st.button("Add", key="en_add_method"):
        if "en_methods" not in st.session_state:
            st.session_state.en_methods = []
        if method_input:
            st.session_state.en_methods.append(method_input)
            st.rerun()
    
    if "en_methods" in st.session_state and st.session_state.en_methods:
        st.write("Methods:", ", ".join(st.session_state.en_methods))
    
    # Collect data
    data = {
        "name": name,
        "expertise": st.session_state.get("en_expertise", []),
        "assignments": st.session_state.get("en_assignments", []),
        "email": email,
        "phone": phone,
        "slogan": slogan,
        "summary": summary,
        "location": location,
        "technologies": st.session_state.get("en_technologies", []),
        "methods": st.session_state.get("en_methods", []),
        "tools": [],
        "certifications": [],
        "educations": [],
        "languages": []
    }
    
    return data

def validate_and_generate_json(data: Dict[str, Any], language: str) -> tuple[bool, str, str]:
    """Validera data och generera JSON"""
    try:
        if language == "Svenska":
            # Rensa tomma fält
            cleaned_data = {k: v for k, v in data.items() if v not in [None, "", []]}
            
            # Konvertera andra_roller från sträng till lista
            for assignment in cleaned_data.get("uppdrag", []):
                if "andra_roller" in assignment and isinstance(assignment["andra_roller"], str):
                    assignment["andra_roller"] = [r.strip() for r in assignment["andra_roller"].split(",") if r.strip()]
            
            profile = ProfilSE(**cleaned_data)
            return True, profile.model_dump_json(indent=2), "✅ Validering lyckades!"
        else:
            # Rensa tomma fält
            cleaned_data = {k: v for k, v in data.items() if v not in [None, "", []]}
            
            # Konvertera other_roles från sträng till lista
            for assignment in cleaned_data.get("assignments", []):
                if "other_roles" in assignment and isinstance(assignment["other_roles"], str):
                    assignment["other_roles"] = [r.strip() for r in assignment["other_roles"].split(",") if r.strip()]
            
            profile = ProfileEN(**cleaned_data)
            return True, profile.model_dump_json(indent=2), "✅ Validation successful!"
    
    except Exception as e:
        return False, "", f"❌ Valideringsfel: {str(e)}"

# Huvudapp
def main():
    st.title("👤 Profil Generator")
    
    # Språkval
    language = st.sidebar.selectbox(
        "🌍 Välj språk / Select language",
        ["Svenska", "English"]
    )
    
    labels = get_labels(language)
    
    # Formulär
    if language == "Svenska":
        data = render_swedish_form()
    else:
        data = render_english_form()
    
    # Knappar
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Rensa formulär" if language == "Svenska" else "🔄 Clear form"):
            st.session_state.clear()
            st.rerun()
    
    with col2:
        if st.button("📄 Generera JSON" if language == "Svenska" else "📄 Generate JSON"):
            is_valid, json_data, message = validate_and_generate_json(data, language)
            
            if is_valid:
                st.success(message)
                st.json(json.loads(json_data))
                
                # Ladda ner knapp
                st.download_button(
                    label="💾 Ladda ner JSON" if language == "Svenska" else "💾 Download JSON",
                    data=json_data,
                    file_name=f"profile_{language.lower()}.json",
                    mime="application/json"
                )
            else:
                st.error(message)
    
    with col3:
        if st.button("👁️ Visa data" if language == "Svenska" else "👁️ Show data"):
            st.write("### Raw data:")
            st.json(data)

if __name__ == "__main__":
    main()
