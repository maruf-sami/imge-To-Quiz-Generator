import streamlit as st
from api_calling import note_generator
from PIL import Image
from api_calling  import generate_audio
import io
from api_calling import generate_quiz
st.title("Note & quiz")
st.markdown("Upload upto 3 images to generate note & quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader("Upload Image",type=["jpg","jpeg","png"],accept_multiple_files=True)
    if images:
        if len(images)>3:
            st.error("Dont upload more than 3 images at a time")
        else:
            st.subheader("uploaded images")
            col = st.columns(len(images))
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)
    selected_box = st.selectbox("Select the difficulty Level",("Easy", "Medium","Hard"),index=None)
    if selected_box:
        st.markdown(f"You selected **{selected_box}** as your diffuculty")

    button = st.button("Click the Button to generate",type="primary")

if button:
    if not images:
        st.error("You must upload at least one images")
    if not selected_box:
        st.error("You must select a difficulty")
    if images and selected_box:
        pill_image = []
        for img in images:
            pill_image.append(Image.open(img))
        with st.container(border=True):
            with st.spinner("Your AI is writing your note:"):
                generated_notes = note_generator(pill_image)
                st.subheader("Note")
            st.markdown(generated_notes)
        with st.container(border=True):
            st.subheader("audio transcription")
            with st.spinner("generating audio"):
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("(","")
                generated_notes = generated_notes.replace(")","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("**","")
                generated_notes = generated_notes.replace("`","")
                generated_notes = generated_notes.replace("","")
                generated_notes = generated_notes.replace("[","")
                generated_notes = generated_notes.replace("]","")
                

                audio= generate_audio(generated_notes)
                st.audio(audio)
        with st.container(border=True):
            st.subheader("Quiz")
            with st.spinner("Generating Quiz"):
                quiz = generate_quiz(generated_notes,selected_box)
                st.markdown(quiz)