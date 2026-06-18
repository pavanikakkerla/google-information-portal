import streamlit as st
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs, unquote

# -------------------------------
# Search History
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# Function: Get Website Content
# -------------------------------
def get_page_content(url):
    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        content = []

        for p in paragraphs[:5]:
            text = p.get_text(strip=True)

            if len(text) > 50:
                content.append(text)

        return "\n\n".join(content)

    except Exception:
        return ""

# -------------------------------
# Streamlit Config
# -------------------------------
st.set_page_config(
    page_title="Google Information Portal",
    page_icon="🔍",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:

    st.header("📜 Search History")

    if len(st.session_state.history) == 0:
        st.write("No searches yet")

    for item in reversed(st.session_state.history):
        st.write("•", item)

# -------------------------------
# Main UI
# -------------------------------
st.title("🔍 Google Information Portal")

st.write("Search the web without using any API")

query = st.text_input(
    "Enter your question",
    placeholder="Example: What is Machine Learning?"
)

# -------------------------------
# Search Button
# -------------------------------
if st.button("Search"):

    if query.strip():

        st.session_state.history.append(query)

        with st.spinner("Searching the web..."):

            search_url = f"https://html.duckduckgo.com/html/?q={query}"

            response = requests.get(
                search_url,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            links = soup.find_all("a")

            results = []

            for link in links:

                href = link.get("href")
                title = link.get_text(strip=True)

                if href and title and "duckduckgo.com/l/" in href:

                    try:

                        real_url = unquote(
                            parse_qs(
                                urlparse(href).query
                            )["uddg"][0]
                        )

                        results.append({
                            "title": title,
                            "url": real_url
                        })

                    except:
                        pass

            # Remove duplicates
            unique_results = []
            seen = set()

            for result in results:

                if result["url"] not in seen:

                    seen.add(result["url"])
                    unique_results.append(result)

            results = unique_results[:5]

        # -------------------------------
        # Search Results
        # -------------------------------
        st.success(f"Found {len(results)} results")

        st.subheader("🌐 Top Search Results")

        for i, result in enumerate(results, 1):

            st.markdown(f"### {i}. {result['title']}")

            st.markdown(
                f"[Open Website]({result['url']})"
            )

            st.markdown("---")

        # -------------------------------
        # Combined Information
        # -------------------------------
        if len(results) > 0:

            st.subheader("📖 Information From Multiple Websites")

            combined_content = ""

            for result in results:

                combined_content += (
                    f"\n\n========== {result['title']} ==========\n\n"
                )

                combined_content += get_page_content(
                    result["url"]
                )

            st.text_area(
                "Extracted Information",
                value=combined_content,
                height=500
            )