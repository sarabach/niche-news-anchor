import asyncio
import os
import certifi
import subprocess
from gtts import gTTS

# Fix for Mac SSL issues
os.environ['SSL_CERT_FILE'] = certifi.where()

class Studio:
    def __init__(self, language: str = "en", tld: str = "com"):
        self.language = language
        self.tld = tld # 'com' for US accent, 'co.uk' for British, 'co.in' for Indian

    async def record_broadcast(self, text: str, output_file: str = "Podcasts/broadcast.mp3"):
        """
        Generates an audio file from the input text using Google TTS (gTTS).
        Falls back to macOS 'say' command if network/SSL fails.
        """
        print(f"Recording broadcast to {output_file}...")
        try:
            # Run gTTS in a separate thread because it's synchronous
            def _save_gtts():
                tts = gTTS(text=text, lang=self.language, tld=self.tld, slow=False)
                tts.save(output_file)
            
            await asyncio.to_thread(_save_gtts)
            print("Recording complete! (Google Neural Voice)")
        except Exception as e:
            print(f"Warning: Neural voice failed ({e}). Switching to backup transmitter (macOS System Voice).")
            # Fallback for Mac
            safe_output = output_file.replace(".mp3", ".m4a")
            subprocess.run(["say", "-o", safe_output, "--data-format=aac", text])
            print(f"Recording complete! (Backup Voice saved to {safe_output})")

if __name__ == "__main__":
    # Test run
    studio = Studio()
    text = "This is a test of the emergency broadcast system. Stay tuned."
    asyncio.run(studio.record_broadcast(text))
