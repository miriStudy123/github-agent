import gradio as gr
import api_agent
import sdk_agent

CSS = """
body, gradio-app {
    background: linear-gradient(135deg, #ede9fe 0%, #fce7f3 50%, #e0f2fe 100%) !important;
}
.gradio-container { max-width: 900px !important; margin: 0 auto !important; }
h1 {
    background: linear-gradient(90deg, #8b5cf6, #ec4899, #f59e0b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 2.6em !important;
}
"""

THEME = gr.themes.Soft(primary_hue="violet", secondary_hue="pink").set(
    body_background_fill="linear-gradient(135deg, #ede9fe 0%, #fce7f3 50%, #e0f2fe 100%)",
    block_background_fill="rgba(255, 255, 255, 0.85)",
    block_border_color="#c4b5fd",
    block_radius="16px",
    button_primary_background_fill="linear-gradient(90deg, #8b5cf6, #ec4899)",
    button_primary_text_color="white",
)

WELCOME = """
<div dir="rtl">

## 👋 שלום מירי!
אני העוזר שלך ל־GitHub. על מה תרצי לשאול?

</div>
"""


def chat(message, history, mode):
    try:
        if mode == "API":
            return api_agent.run_agent(message)
        return sdk_agent.run_agent(message)
    except Exception as e:
        return f"⚠️ Something went wrong, please try again.\n\n{e}"


demo = gr.ChatInterface(
    fn=chat,
    title="🤖 GitHub Assistant",
    description="Your personal agent for exploring your GitHub activity",
    chatbot=gr.Chatbot(height=480, placeholder=WELCOME),
    textbox=gr.Textbox(placeholder="Ask about your repos...", scale=7),
    additional_inputs=[gr.Radio(["API", "SDK"], value="API", label="Agent version")],
    additional_inputs_accordion=gr.Accordion(label="⚙️ Settings", open=True),
    examples=[
        ["What did I work on this month?", "API"],
        ["Which repo haven't I touched for the longest time?", "API"],
        ["Summarize my last commits in practicode-5-CVsite", "SDK"],
    ],
)

if __name__ == "__main__":
    demo.launch(inbrowser=True, theme=THEME, css=CSS)