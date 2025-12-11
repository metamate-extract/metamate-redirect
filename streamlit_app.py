import streamlit as st

# Set page config for better UX during redirect
st.set_page_config(
    page_title="MetaMate - Redirecting...",
    page_icon="🔄"
)

# Inject JavaScript for automatic redirect
st.markdown(
    """
    <meta http-equiv="refresh" content="0; url=https://metamate.online">
    <script type="text/javascript">
        window.location.href = "https://metamate.online";
    </script>
    """,
    unsafe_allow_html=True
)

# Fallback message in case redirect doesn't work automatically
st.write("Redirecting to [metamate.online](https://metamate.online)...")
st.write("If you are not redirected automatically, [click here](https://metamate.online).")