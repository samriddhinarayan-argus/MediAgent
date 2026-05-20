import React, { useEffect, useRef, useState } from "react";
import MessageBubble from "./MessageBubble";
import { PaperAirplaneIcon } from "@heroicons/react/24/solid";
import { sendChatMessage } from "./chatservice";
import {v4 as uuidv4} from 'uuid';

export type Message = { role: "assistant" | "user"; content: string; ts: number };

export default function Chatbot() {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content:
        `Hello! Welcome to the clinic. How can I help you?`,
      ts: Date.now(),
    },
  ]);

  const [uuid,setUuid]= useState("");
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const endRef = useRef<HTMLDivElement | null>(null);
  const textAreaRef = useRef<HTMLTextAreaElement | null>(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  useEffect(() => {
    if (textAreaRef.current) {
      textAreaRef.current.style.height = "40px";
      textAreaRef.current.style.height = textAreaRef.current.scrollHeight + "px";
    }
  }, [input]);

  useEffect(()=>{
    setUuid(uuidv4());
  },[])

  const send = async () => {
    const q = input.trim();
    if (!q) return;

    const userMsg: Message = { role: "user", content: q, ts: Date.now() };
    setMessages((m) => [...m, userMsg]);
    setInput("");
    setLoading(true);

     const result = await sendChatMessage(q,uuid);

    const botMsg: Message = {
      role: "assistant",
      content: result.answer,
      ts: Date.now(),
    };

    setMessages((m) => [...m, botMsg]);
    setLoading(false);
  };

  const onKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send();
    }
  };

  return (
    
    <div className="w-full bg-gray-900 h-full flex flex-col gap-4 overflow-y-auto">
       <div className="flex-1 bg-gray-800 rounded-md shadow p-6 overflow-y-auto min-h-[200px]">
        {messages.map((m, idx) => (
          <MessageBubble key={idx} msg={m} />
        ))}
        <div ref={endRef} />
      </div>

      <div className="bg-gray-900 text-white p-4 rounded-lg shadow flex items-end gap-3">
        <div className="flex-1 relative">
          <textarea
            ref={textAreaRef}
            className="w-full border text-white  rounded-lg p-3 pr-12 resize-none overflow-hidden leading-5 focus:outline-none"
            placeholder="Enter to chat ...."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={onKeyDown}
            disabled={loading}
          />

          <button
            onClick={send}
            disabled={loading}
            className="absolute right-3 bottom-3 text-argPurple hover:text-purple-600 transition py-1"
          >
            <PaperAirplaneIcon className="h-6 w-6" />
          </button>
        </div>
      </div>
    </div>
  );
}
