import flet as ft
import flet_audio as fta

def main(page: ft.Page):
    songs = [{"file": "audio/black_hole.mp3", "title": "Supermassive Black Hole", "artist": "Muse", "album": "Black Holes and Revelations"},
        {"file":"audio/Clarity.mp3", "title": "Clarity", "artist": "Zedd", "album": "debut studio album"},
        {"file": "audio/Lean_On.mp3", "title": "Lean On", "artist": "Major Lazer and DJ Snake (featuring MØ)", "album": "Peace Is the Mission"},
        {"file": "audio/prima.mp3", "title": "Primadonna", "artist": "MARINA", "album": "Electra Heart"},
        {"file":"audio/sing.mp3", "title": "Don't You Worry 'Bout A Thing", "artist": "Tori Kelly", "album": "Sing: Original Motion Picture Soundtrack.  "}]
    

    current_index = 0


    topicText = ft.Text(value="Music Player",  size=40, bgcolor="#CABBF7", color="#4824B5")
 
    titleText = ft.Text(value=" ",  size=20, bgcolor="#F8E1FF", color="#E187ED")
 
    artistText = ft.Text(value=" ",  size=20,  bgcolor="#EAC3F6", color="#8218DF")
 
    albumText = ft.Text(value=" ",  size=20,  bgcolor="#CAFFFF", color="#1156B1")


    audio1 = fta.Audio(src=songs[current_index]["file"], volume=1.0)

    def update_text():
        song = songs[current_index]
        titleText.value = f"🎵 TITLE: {song['title']}"
        artistText.value = f"✍️ Artist: {song['artist']}"
        albumText.value = f"🎶Album: {song['album']}"
        page.update()

    async def playAudio(e):
        audio1.src = songs[current_index]["file"]
        update_text()
        await audio1.play()


    async def choose_nextSong(e):
        nonlocal current_index
        current_index = (current_index + 1) % len(songs)
        audio1.src = songs[current_index]["file"]
        update_text()
        await audio1.play()

    async def choose_backSong(e):
        nonlocal current_index
        current_index = (current_index - 1) % len(songs)
        audio1.src = songs[current_index]["file"]
        update_text()
        await audio1.play()

    async def choose_pauseAudio(e):
        await audio1.pause()
    
    async def choose_resumeAudio(e):
        await audio1.resume()

    

    playsongButton = ft.Button(content="Play", on_click=playAudio, bgcolor="#F9D5FF", width=200, height=40)
   
    pausesongButton = ft.Button(content="Pause", on_click=choose_pauseAudio, bgcolor="#DAA2FF",  width=200, height=40)
  
    resumesongButton = ft.Button(content="Resume", on_click=choose_resumeAudio, bgcolor="#ABA4FF",  width=200, height=40)
  
    backButton = ft.Button(content="Go back", on_click=choose_backSong, bgcolor="#A4F1FF", width=200, height=40)
 
    nextsongButton = ft.Button(content="Next Song", on_click=choose_nextSong, bgcolor="#A0C0FF",  width=200, height=40)
 
    update_text()

    page.add(topicText, titleText, artistText, albumText, playsongButton, pausesongButton, resumesongButton, nextsongButton, backButton)

ft.run(main=main, assets_dir="assets")