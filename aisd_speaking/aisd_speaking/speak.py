#!/usr/bin/env python

import io
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
from aisd_msgs.srv import Speak

import rclpy
from rclpy.node import Node



class SpeakService(Node):

    def __init__(self):
        super().__init__('speak_service')
        self.srv = self.create_service(Speak, 'speak', self.speak_callback)

    def speak_callback(self, request, response):

        with io.BytesIO() as f:                                  # Start streaming to memory buffer
            gTTS(text=request.words, lang='en').write_to_fp(f)   # Convert words to audio and write it to the buffer
            f.seek(0)                                            # rewind to the beginning of buffer
            song = AudioSegment.from_file(f, format="mp3")       # Load the audio data from the buffer into song
             
            play(song)                                           # Play the song
            response.response = "OK"                             # set sewrvice response to OK

            return response                                      # return response to client.




def main():
    rclpy.init()

    speak_service = SpeakService()

    rclpy.spin(speak_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()