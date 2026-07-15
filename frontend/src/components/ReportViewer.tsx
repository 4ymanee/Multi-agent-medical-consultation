import React from 'react';
import ReactMarkdown from 'react-markdown';

export const ReportViewer = ({ report }: { report: string }) => {
  return (
    <div className="bg-white rounded-2xl shadow-2xl overflow-hidden max-w-4xl mx-auto border border-slate-100">
      <div className="bg-gradient-to-r from-blue-600 to-indigo-700 p-6 text-white text-center">
        <h2 className="text-2xl font-bold">Rapport d'Orientation Clinique</h2>
        <p className="text-blue-100 mt-2 text-sm">Généré par le Système Multi-Agents</p>
      </div>
      <div className="p-8 prose prose-slate max-w-none prose-headings:text-slate-800 prose-a:text-blue-600">
        <ReactMarkdown>{report}</ReactMarkdown>
      </div>
      <div className="bg-orange-50 border-t border-orange-100 p-6 text-center">
        <p className="text-orange-800 font-semibold italic">
          ⚠️ Ce système ne remplace pas une consultation médicale.
        </p>
      </div>
    </div>
  );
};
