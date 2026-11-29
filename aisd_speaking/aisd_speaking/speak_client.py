#!/usr/bin/env python

from std_msgs.msg import String
from aisd_msgs.srv import Speak
import rclpy
from rclpy.node import Node

class SpeakClient(Node):
    def __init__(self):
        super().__init__('speak_client')
        self.cli = self.create_client(Speak, 'speak')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = Speak.Request()
        self.subscription = self.create_subscription(
            String,
            'words',
            self.listener_callback,
            1)
        self.subscription  # prevent unused variable warning
        self.word_msg_cnt = 0
        self.word_msg_start_cnt = 0
        self.speak_words = True
        #self.skipping_word_msgs_done = True

    def listener_callback(self, msg):
        
        self.word_msg_cnt += 1

        self.get_logger().info('I heard tgk: "%s"' % msg.data)
        self.get_logger().info('msg_no (%s) length tgk: "%s"' % (self.word_msg_cnt, len(msg.data)))
        self.get_logger().info('KT: speak_words = %s ' % str(self.speak_words)) 



        if self.speak_words:
            self.speak_words = False
            self.word_msg_start_cnt = self.word_msg_cnt

        #KT
            if msg.data == "":
                self.get_logger().info('KT: No words detected. ')
                self.speak_words = True
            else:
                self.get_logger().info('KT: Sending request to speak service.')
                response = self.send_request('I heard: "%s"' % msg.data)
                
        else:
            # Skip the next  word messages to avoid overlapping speech. 
            if self.word_msg_cnt - self.word_msg_start_cnt < 3:
                self.get_logger().info('KT: mgs:(%s) - Skipping this word message to avoid overlapping speech.' % self.word_msg_cnt )
                #self.skipping_word_msgs_done = False
            else:
                self.speak_words = True
                self.get_logger().info('KT: Ready to speak again.')

        


    def send_request(self, text):
        self.req.words = text
        self.future = self.cli.call_async(self.req)
       # rclpy.spin_until_future_complete(self, self.future)
        self.future.add_done_callback(self.response_callback)
        #self.executor.spin_until_future_complete(self.future)
        return self.future.result()

    def response_callback(self, future):
    
        result = future.result()
    
        self.get_logger().info(
            f'Response callback received: {result}'
        )

        # Start recording.
        #if self.skipping_word_msgs_done :
        #    self.speak_words = True
        #    self.get_logger().info('KT: Ready to speak again.')


def main(args=None):

    rclpy.init(args=args)
    speak_client = SpeakClient()
    rclpy.spin(speak_client)
    speak_client.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
