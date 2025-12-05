import edge_tts
import asyncio

class Studio:
    def __init__(self, voice: str = "en-US-AriaNeural"):
        self.voice = voice

    async def record_broadcast(self, text: str, output_file: str = "broadcast.mp3"):
        """
        Generates an MP3 file from the input text using Edge TTS.
        """
        print(f"Recording broadcast to {output_file}...")
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(output_file)
        print("Recording complete!")

if __name__ == "__main__":
    # Test run
    studio = Studio()
    text = "This is a test of the emergency broadcast system. Stay tuned."
    asyncio.run(studio.record_broadcast(text))
