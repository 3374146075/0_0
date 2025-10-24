import streamlit as st

st.set_page_config(page_title='Style', page_icon='🎵')

st.header("🤩霉霉👄")

songs = [
    {
        "cover": "https://p1.music.126.net/-OmM02npKPBfP-miFvXDSQ==/109951164310338773.jpg?param=200y200",
        "name": "Style",
        "singer": "Taylor Swift ",
        "duration": "3.48",
        "audio": "https://music.163.com/song/media/outer/url?id=484668645.mp3"
    }
]

if 'current_song_idx' not in st.session_state:
    st.session_state.current_song_idx = 0
current_song = songs[st.session_state.current_song_idx]

col1, col2 = st.columns([1, 3])
with col1:
    st.image(current_song["cover"], caption="专辑封面", use_container_width=True)
with col2:
    st.header(current_song["name"])
    st.write(f"歌手: {current_song['singer']}")
    st.write(f"时长: {current_song['duration']}")

col3, col4 = st.columns(2)
with col3:
    st.button("⏪ 上一首", on_click=lambda: st.session_state.update(current_song_idx=(st.session_state.current_song_idx - 1) % len(songs)))
with col4:
    st.button("⏩ 下一首", on_click=lambda: st.session_state.update(current_song_idx=(st.session_state.current_song_idx + 1) % len(songs)))

st.audio(current_song["audio"])
