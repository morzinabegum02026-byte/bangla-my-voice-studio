
import gradio as gr

def generate_voice(audio, transcript, text):
    if audio is None:
        raise gr.Error("প্রথমে নিজের ভয়েস আপলোড করুন।")

    if not transcript.strip():
        raise gr.Error("ভয়েসের কথাগুলো লিখুন।")

    if not text.strip():
        raise gr.Error("বাংলা লেখা লিখুন।")

    raise gr.Error(
        "AI মডেল এখনো সংযুক্ত করা হয়নি। পরবর্তী ধাপে সেটি যুক্ত করব।"
    )


with gr.Blocks(title="Bangla My Voice Studio") as app:

    gr.Markdown("""
    # 🎙️ Bangla My Voice Studio
    ### নিজের কণ্ঠে বাংলা Text থেকে Voice তৈরি করুন
    """)

    audio = gr.Audio(
        label="১. নিজের Demo Voice Upload করুন",
        type="filepath"
    )

    transcript = gr.Textbox(
        label="২. Demo Voice-এ কী বলেছেন?",
        placeholder="আপনার অডিওতে বলা কথাগুলো লিখুন"
    )

    text = gr.Textbox(
        label="৩. বাংলা Text লিখুন",
        lines=5,
        placeholder="এখানে আপনার বাংলা লেখা লিখুন..."
    )

    generate = gr.Button(
        "Generate My Voice",
        variant="primary"
    )

    output = gr.Audio(label="আপনার তৈরি ভয়েস")

    generate.click(
        generate_voice,
        inputs=[audio, transcript, text],
        outputs=output
    )


app.launch()
