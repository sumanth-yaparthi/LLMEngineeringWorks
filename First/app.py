
import streamlit as st
from GenerateBrouchers import create_brochure

# Page configuration
st.set_page_config(
    page_title="AI Brochure Generator",
    page_icon="📄",
    layout="wide"
)

# Application title
st.title("📄 AI Company Brochure Generator")

st.write(
    "Generate a professional and engaging company brochure "
    "using the company's website."
)

# User inputs
company_name = st.text_input(
    "Company Name",
    placeholder="Enter company name"
)

website_url = st.text_input(
    "Company Website URL",
    placeholder="https://www.example.com"
)

# Generate brochure renders after whole response is ready
# if st.button("Generate Brochure", type="primary"):

#     if not company_name.strip() or not website_url.strip():
#         st.warning("Please enter both company name and website URL.")

#     elif not website_url.strip().startswith(("http://", "https://")):
#         st.warning("Please enter a valid URL starting with http:// or https://.")

#     else:
#         try:
#             with st.spinner("Reading website and generating brochure..."):
#                 brochure = create_brochure(
#                     company_name.strip(),
#                     website_url.strip()
#                 )

#             st.success("Brochure generated successfully!")

#             st.subheader("Generated Company Brochure")
#             st.markdown(brochure)

#         except Exception as e:
#             st.error("Unable to generate the brochure. Please check the terminal for details.")
#             print(f"Brochure generation error: {e}")


# Generate brochure like streaming response
if st.button("Generate Brochure", type="primary"):

    if not company_name.strip() or not website_url.strip():
        st.warning("Please enter both company name and website URL.")

    elif not website_url.strip().startswith(("http://", "https://")):
        st.warning("Please enter a valid URL starting with http:// or https://.")

    else:
        try:
            st.subheader("Generated Company Brochure")

            with st.spinner("Reading website and generating brochure..."):
                brochure = create_brochure(
                    company_name.strip(),
                    website_url.strip()
                )

                st.write_stream(brochure)

            st.success("Brochure generated successfully!")

        except Exception as e:
            st.error("Unable to generate the brochure. Please check the terminal for details.")
            print(f"Brochure generation error: {e}")