import base64
import datetime as dt
import streamlit as st
from jinja2 import Environment, BaseLoader, select_autoescape

st.set_page_config(page_title="HTML Email Visual Editor", layout="centered")
st.title("📧 HTML Email Visual Editor")
st.caption("Edit brand variables, colors, logo, and preview the email live. Export a single inline-styled HTML file.")

# --------------------------
# Default Jinja2 template
# --------------------------
DEFAULT_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{{ headline_text }} | {{ brand_name }}</title>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
</head>
<body style="margin:0; padding:0; font-family:{{ font_family }}, Arial, sans-serif; background-color:{{ body_bg }}; color:{{ text_color }};">

  <table width="100%" cellpadding="0" cellspacing="0" border="0" role="presentation">
    <tr>
      <td align="center">
        <!-- Container -->
        <table width="{{ container_width }}" cellpadding="20" cellspacing="0" border="0" role="presentation"
               style="border:1px solid {{ container_border }}; border-radius: {{ border_radius }}px; background:#ffffff;">
          <tr>
            <td align="center" style="padding-bottom:0;">
              {% if logo_uri %}
              <img src="{{ logo_uri }}" alt="{{ brand_name }} Logo" width="80"
                   style="display:block; border:0; outline:none; text-decoration:none;" />
              {% endif %}
              <h1 style="color:{{ text_color }}; font-size:{{ h1_size }}px; margin:10px 0 0 0;">{{ headline_text }}</h1>
            </td>
          </tr>

          <tr>
            <td style="border:{{ border1_width }} solid {{ border_primary }}; padding:20px; text-align:center; border-radius: {{ border_radius }}px;">
              <h2 style="margin:0;">{{ restaurant_name }}</h2>
              <p style="font-size:16px; margin-top:10px;">
                You have provided outstanding customer service in restaurant and a customer has shared the details via the Customer Satisfaction Survey.
              </p>
            </td>
          </tr>

          <tr>
            <td style="border:1px solid {{ container_border }}; background-color:#f7f7f7; border-radius: {{ border_radius }}px;">
              <h3 style="margin-top:0;">Customer Comment:</h3>
              <p style="font-style:italic; font-size:16px;">"{{ customer_comment | e | replace('\\n','<br>') | safe }}"</p>
              <p><strong>Visit Date:</strong> {{ visit_date }}</p>
              <p><strong>Survey Date:</strong> {{ survey_date }}</p>
              <p><strong>Restaurant ID:</strong> {{ restaurant_id }}</p>
            </td>
          </tr>

          <tr>
            <td style="border:{{ border2_width }} solid {{ border_secondary }}; background-color:{{ notice_bg }}; border-radius: {{ border_radius }}px;">
              <p style="font-size:16px; margin:0;">
                <strong>Congratulations from {{ brand_name }} for providing outstanding customer service.</strong><br>
                Please share this with your team to celebrate!
              </p>
            </td>
          </tr>

          <tr>
            <td style="font-size:11px; color:#555;">
              <p>This message was sent via an automated system; please do not reply to this email address. This email and information within it is confidential and intended solely for the individual or entity it is addressed to.</p>
              <p style="font-size:10px;">Copyright © {{ current_year }} Service Management Group. All rights reserved.</p>
            </td>
          </tr>
        </table>
        <!-- End Container -->
      </td>
    </tr>
  </table>

</body>
</html>"""

# --------------------------
# Helpers
# --------------------------
def image_file_to_data_uri(uploaded, mime_fallback="image/png"):
    """Return a data: URI for the uploaded image (good for a single-file HTML demo)."""
    if uploaded is None:
        return None
    data = uploaded.read()
    mime = uploaded.type or mime_fallback
    b64 = base64.b64encode(data).decode("utf-8")
    return f"data:{mime};base64,{b64}"

def render_html(template_str, **context):
    env = Environment(loader=BaseLoader(), autoescape=select_autoescape(["html", "xml"]))
    template = env.from_string(template_str)
    return template.render(**context)

# --------------------------
# Sidebar controls
# --------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    st.subheader("Brand & content")
    logo_file = st.file_uploader("Logo (drag & drop)", type=["png", "jpg", "jpeg", "gif", "svg"])
    brand_name = st.text_input("Brand name", value="Your Brand")
    headline_text = st.text_input("Headline", value="CONGRATULATIONS!")
    restaurant_name = st.text_input("Restaurant name", value="Restaurant Name")
    customer_comment = st.text_area(
        "Customer comment",
        value="The staff were extremely helpful, especially Faye! They happily helped me pick out what I was looking for—thank you!"
    )
    visit_date = st.date_input("Visit date", value=dt.date(2025, 2, 26)).strftime("%d/%m/%Y")
    survey_date = st.date_input("Survey date", value=dt.date(2025, 2, 27)).strftime("%d/%m/%Y")
    restaurant_id = st.text_input("Restaurant ID", value="12345")

    st.subheader("🎨 Styles")
    border_primary = st.color_picker("Primary border (top card)", value="#fbbc08")
    border_secondary = st.color_picker("Secondary border (notice)", value="#fbbc05")
    notice_bg = st.color_picker("Notice background", value="#fff3cd")
    text_color = st.color_picker("Body text", value="#000000")
    container_border = st.color_picker("Container border", value="#dddddd")
    body_bg = st.color_picker("Page background", value="#ffffff")

    border1_px = st.slider("Top card border width (px)", 1, 12, 2)
    border2_px = st.slider("Notice border width (px)", 1, 12, 2)
    border_radius = st.slider("Border radius (px)", 0, 24, 6)
    container_width = st.slider("Container width (px)", 400, 800, 600, step=10)
    h1_size = st.slider("Headline size (px)", 18, 40, 24)
    font_family = st.selectbox("Font family (fallbacks included)", ["Arial", "Tahoma", "Verdana", "Trebuchet MS", "Georgia", "Times New Roman"])

# Build context for the template
context = dict(
    logo_uri=image_file_to_data_uri(logo_file),
    brand_name=brand_name,
    headline_text=headline_text,
    restaurant_name=restaurant_name,
    customer_comment=customer_comment,
    visit_date=visit_date,
    survey_date=survey_date,
    restaurant_id=restaurant_id,
    border_primary=border_primary,
    border_secondary=border_secondary,
    notice_bg=notice_bg,
    text_color=text_color,
    container_border=container_border,
    body_bg=body_bg,
    container_width=container_width,
    h1_size=h1_size,
    border_radius=border_radius,
    font_family=font_family,
    border1_width=f"{border1_px}px",
    border2_width=f"{border2_px}px",
    current_year=dt.datetime.now().year,
)

# Optional: allow swapping in your own HTML template at runtime
tpl_file = st.file_uploader("Optional: Use a custom template.html (Jinja2 variables supported)", type=["html"], key="tpl")
template_str = tpl_file.read().decode("utf-8") if tpl_file else DEFAULT_TEMPLATE

# --------------------------
# Render + Preview
# --------------------------
html = render_html(template_str, **context)

st.subheader("Preview")
st.components.v1.html(html, height=900, scrolling=True)

# --------------------------
# Export
# --------------------------
st.subheader("Export")
st.download_button(
    "Download HTML",
    data=html.encode("utf-8"),
    file_name="congratulations_email.html",
    mime="text/html",
)

with st.expander("Show HTML source"):
    st.text_area("HTML", value=html, height=320)

st.info(
    "This is a demo. For production email sends, keep styles inline (as here), "
    "avoid external fonts, and test in a tool like Email on Acid or Litmus. "
    "Embedding the logo as a data: URI is perfect for a demo; in real sends, most ESPs prefer hosted image URLs or CID attachments."
)
