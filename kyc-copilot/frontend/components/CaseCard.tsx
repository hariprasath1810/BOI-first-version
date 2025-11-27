'use client';

import { KYCCase } from '@/lib/api';
import Link from 'next/link';

interface CaseCardProps {
  case: KYCCase;
}

export default function CaseCard({ case: kycCase }: CaseCardProps) {
  const getRiskBadgeClass = (risk: string) => {
    switch (risk.toLowerCase()) {
      case 'low':
        return 'badge-low';
      case 'medium':
        return 'badge-medium';
      case 'high':
        return 'badge-high';
      case 'critical':
        return 'badge-critical';
      default:
        return 'badge-medium';
    }
  };

  const getPriorityColor = (priority: string) => {
    switch (priority.toLowerCase()) {
      case 'high':
        return 'text-red-600';
      case 'medium':
        return 'text-yellow-600';
      default:
        return 'text-green-600';
    }
  };

  return (
    <Link href={`/cases/${kycCase.customer_id}`}>
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 card-hover cursor-pointer">
        <div className="flex justify-between items-start mb-4">
          <div>
            <h3 className="text-lg font-semibold text-gray-900">{kycCase.name}</h3>
            <p className="text-sm text-gray-500">{kycCase.customer_id}</p>
          </div>
          <span className={`badge ${getRiskBadgeClass(kycCase.risk_level)}`}>
            {kycCase.risk_level}
          </span>
        </div>

        <div className="space-y-2 mb-4">
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Type:</span>
            <span className="font-medium">{kycCase.customer_type}</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Risk Score:</span>
            <span className="font-medium">{kycCase.risk_score}/100</span>
          </div>
          <div className="flex justify-between text-sm">
            <span className="text-gray-600">Priority:</span>
            <span className={`font-medium ${getPriorityColor(kycCase.case_priority)}`}>
              {kycCase.case_priority}
            </span>
          </div>
        </div>

        {kycCase.missing_documents.length > 0 && (
          <div className="mb-4">
            <p className="text-xs text-gray-500 mb-1">Missing Documents:</p>
            <div className="flex flex-wrap gap-1">
              {kycCase.missing_documents.slice(0, 2).map((doc, idx) => (
                <span
                  key={idx}
                  className="text-xs bg-gray-100 text-gray-700 px-2 py-1 rounded"
                >
                  {doc}
                </span>
              ))}
              {kycCase.missing_documents.length > 2 && (
                <span className="text-xs bg-gray-100 text-gray-700 px-2 py-1 rounded">
                  +{kycCase.missing_documents.length - 2} more
                </span>
              )}
            </div>
          </div>
        )}

        <div className="flex justify-between items-center pt-4 border-t border-gray-100">
          <span className="text-xs text-gray-500">Due: {kycCase.due_date}</span>
          <span className={`text-xs font-medium ${
            kycCase.case_status === 'Completed' ? 'text-green-600' : 'text-blue-600'
          }`}>
            {kycCase.case_status}
          </span>
        </div>
      </div>
    </Link>
  );
}
