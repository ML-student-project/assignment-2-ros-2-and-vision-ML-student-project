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
        self.get_logger().info('KT: speak_callback: I heard: "%s"' % request.words)

        try:
            with io.BytesIO() as f:
                gTTS(text=request.words, lang='en').write_to_fp(f)
                f.seek(0)
                song = AudioSegment.from_file(f, format="mp3")
                
                self.get_logger().info('KT: Starting audio playback')

                play(song)

                self.get_logger().info('KT: Audio playback completed')

            response.response = "OK"

        except Exception as e:
              self.get_logger().error(f'KT: Speak service failed: {e}')
              response.response = f"ERROR: {str(e)}"

        return response




def main():
    rclpy.init()

    speak_service = SpeakService()

    rclpy.spin(speak_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()