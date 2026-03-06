import React, { useState } from 'react';
import MDEditor from '@uiw/react-md-editor';

function PRDEditor({ content, onSave, onExport }) {
  const [editedContent, setEditedContent] = useState(content || '');

  const handleSave = () => {
    if (onSave) {
      onSave(editedContent);
    }
  };

  const handleExportMarkdown = () => {
    const blob = new Blob([editedContent], { type: 'text/markdown' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'prd.md';
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleExportPDF = () => {
    // Simple PDF export - in production, use a proper PDF library
    alert('PDF export: In production, integrate with backend PDF generation endpoint');
    if (onExport) {
      onExport('pdf');
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <div className="flex justify-between items-center mb-4">
        <h3 className="text-xl font-bold text-gray-800">PRD Editor</h3>
        <div className="space-x-2">
          <button
            onClick={handleSave}
            className="bg-green-600 hover:bg-green-700 text-white font-bold py-2 px-4 rounded"
          >
            Save
          </button>
          <button
            onClick={handleExportMarkdown}
            className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
          >
            Export Markdown
          </button>
          <button
            onClick={handleExportPDF}
            className="bg-purple-600 hover:bg-purple-700 text-white font-bold py-2 px-4 rounded"
          >
            Export PDF
          </button>
        </div>
      </div>

      <div data-color-mode="light">
        <MDEditor
          value={editedContent}
          onChange={setEditedContent}
          height={600}
          preview="live"
        />
      </div>
    </div>
  );
}

export default PRDEditor;
