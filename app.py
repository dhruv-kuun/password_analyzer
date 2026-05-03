import streamlit as st
from analyzer import analyze_password

st.set_page_config(page_title="Password Analyzer", page_icon="🔐")

st.title("🔐 Password Strength Analyzer")
st.markdown("Enter a password below to evaluate its strength, complexity, and uniqueness.")

password = st.text_input("Enter Password", type="password")

if password:
    results = analyze_password(password)
    
    # Display Score
    st.subheader("Strength Score")
    score = results["score"]
    
    colors = ["#ff4b4b", "#ff9100", "#ffea00", "#00c853", "#00c853"]
    labels = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"]
    
    st.markdown(f"<h3 style='color: {colors[score]};'>{labels[score]} ({score}/4)</h3>", unsafe_allow_html=True)
    st.progress(score / 4)
    
    # Columns for Entropy and Commonality
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Entropy (bits)", results["entropy"])
        if results["entropy"] < 40:
            st.caption("Low entropy (easily guessable)")
        elif results["entropy"] < 60:
            st.caption("Moderate entropy")
        else:
            st.caption("High entropy (very secure)")
            
    with col2:
        is_common = results["is_common"]
        st.metric("Common Password", "Yes ⚠️" if is_common else "No ✅")
    
    # Missing Criteria
    if results["missing_criteria"]:
        st.subheader("Missing Criteria")
        for item in results["missing_criteria"]:
            st.write(f"- ❌ Missing {item}")
    else:
        st.success("✅ Meets all basic complexity criteria!")
        
    # Feedback & Suggestions
    if results["suggestions"]:
        st.subheader("Suggestions for Improvement")
        for suggestion in results["suggestions"]:
            if suggestion:
                st.info(f"💡 {suggestion}")
                
    if results["feedback"].get("warning"):
        st.warning(f"⚠️ {results['feedback']['warning']}")
