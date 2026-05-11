"use client";
import { Upload, FileText, Loader2, CheckCircle } from "lucide-react";
import { useState, useRef } from "react";
import axios from "axios";

export default function Sidebar({ onUploadComplete }: { onUploadComplete: (filename: string) => void }) {
  const [uploading, setUploading] = useState(false);
  const [files, setFiles] = useState<string[]>([]);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setUploading(true);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post("http://localhost:8000/api/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" }
      });
      
      setFiles(prev => [...prev, file.name]);
      onUploadComplete(file.name);
    } catch (error) {
      console.error("Upload failed", error);
      alert("Upload failed. Please ensure the backend is running and you uploaded a valid PDF.");
    } finally {
      setUploading(false);
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  };

  return (
    <div className="w-64 bg-gray-900 text-white h-screen flex flex-col border-r border-gray-800">
      <div className="p-4 border-b border-gray-800">
        <h1 className="text-xl font-bold flex items-center gap-2">
          <FileText className="text-blue-500" />
          PDF Chat AI
        </h1>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4">
        <h2 className="text-xs uppercase text-gray-500 font-semibold mb-3">Your Documents</h2>
        {files.length === 0 ? (
          <p className="text-sm text-gray-500 italic">No documents uploaded yet.</p>
        ) : (
          <ul className="space-y-2">
            {files.map((filename, idx) => (
              <li key={idx} className="flex items-center gap-2 text-sm bg-gray-800 p-2 rounded-md">
                <CheckCircle className="w-4 h-4 text-green-500" />
                <span className="truncate" title={filename}>{filename}</span>
              </li>
            ))}
          </ul>
        )}
      </div>

      <div className="p-4 border-t border-gray-800">
        <input 
          type="file" 
          accept=".pdf" 
          ref={fileInputRef}
          onChange={handleFileUpload} 
          className="hidden" 
        />
        <button 
          onClick={() => fileInputRef.current?.click()}
          disabled={uploading}
          className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-blue-800 text-white font-medium py-2 px-4 rounded-md flex items-center justify-center gap-2 transition-colors"
        >
          {uploading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Upload className="w-4 h-4" />}
          {uploading ? "Uploading..." : "Upload PDF"}
        </button>
      </div>
    </div>
  );
}
