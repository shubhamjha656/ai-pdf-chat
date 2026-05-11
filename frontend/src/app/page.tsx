"use client";

import { useState } from "react";
import Sidebar from "@/components/Sidebar";
import Chat from "@/components/Chat";

export default function Home() {
  const [documents, setDocuments] = useState<string[]>([]);

  const handleUploadComplete = (filename: string) => {
    setDocuments(prev => [...prev, filename]);
  };

  return (
    <main className="flex h-screen w-full overflow-hidden bg-white">
      <Sidebar onUploadComplete={handleUploadComplete} />
      <Chat />
    </main>
  );
}
