'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Sidebar from '@/components/Sidebar';
import { kycApi, KYCCase, CaseSummary, RiskRating, CustomerEmail } from '@/lib/api';

export default function CaseDetailsPage() {
  const params = useParams();
  const router = useRouter();
  const customerId = params.id as string;

  const [kycCase, setKycCase] = useState<KYCCase | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  
  const [aiSummary, setAiSummary] = useState<CaseSummary | null>(null);
  const [aiRisk, setAiRisk] = useState<RiskRating | null>(null);
  const [aiEmail, setAiEmail] = useState<CustomerEmail | null>(null);
  
  const [loadingSummary, setLoadingSummary] = useState(false);
  const [loadingRisk, setLoadingRisk] = useState(false);
  const [loadingEmail, setLoadingEmail] = useState(false);
  
  const [analystNotes, setAnalystNotes] = useState('');
  const [finalRiskLevel, setFinalRiskLevel] = useState('');

  useEffect(() => {
    loadCase();
  }, [customerId]);

  const loadCase = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await kycApi.getCase(customerId);
      setKycCase(data);
      setFinalRiskLevel(data.risk_level);
      setAnalystNotes(data.analyst_notes || '');
    } catch (err: any) {
      setError(err.message || 'Failed to load case');
    } finally {
      setLoading(false);
    }
  };

  const generateSummary = async () => {
    try {
      setLoadingSummary(true);
      const summary = await kycApi.generateSummary(customerId);
      setAiSummary(summary);
      // Reload case to get auto-generated notes
      await loadCase();
    } catch (err: any) {
      alert('Failed to generate summary: ' + err.message);
    } finally {
      setLoadingSummary(false);
    }
  };

  const generateRiskAssessment = async () => {
    try {
      setLoadingRisk(true);
      const risk = await kycApi.suggestRiskRating(customerId);
      setAiRisk(risk);
      setFinalRiskLevel(risk.suggested_risk_level);
      // Reload case to get updated auto-generated notes
      await loadCase();
    } catch (err: any) {
      alert('Failed to generate risk assessment: ' + err.message);
    } finally {
      setLoadingRisk(false);
    }
  };

  const generateEmail = async () => {
    if (!kycCase) return;
    try {
      setLoadingEmail(true);
      const email = await kycApi.generateCustomerEmail(
        customerId,
        kycCase.missing_documents
      );
      setAiEmail(email);
    } catch (err: any) {
      alert('Failed to generate email: ' + err.message);
    } finally {
      setLoadingEmail(false);
    }
  };

  const completeCase = async (approved: boolean) => {
    if (!analystNotes.trim()) {
      alert('Please add analyst notes before completing the case');
      return;
    }

    try {
      await kycApi.completeCase(customerId, analystNotes, finalRiskLevel, approved);
      alert(`Case ${approved ? 'approved' : 'rejected'} successfully!`);
      router.push('/cases');
    } catch (err: any) {
      alert('Failed to complete case: ' + err.message);
    }
  };

  if (loading) {
    return (
      <div className="flex min-h-screen bg-gray-50">
        <Sidebar />
        <main className="ml-64 flex-1 p-8">
          <div className="flex items-center justify-center h-64">
            <div className="text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
              <p className="mt-4 text-gray-600">Loading case details...</p>
            </div>
          </div>
        </main>
      </div>
    );
  }

  if (error || !kycCase) {
    return (
      <div className="flex min-h-screen bg-gray-50">
        <Sidebar />
        <main className="ml-64 flex-1 p-8">
          <div className="bg-red-50 border border-red-200 rounded-lg p-4">
            <p className="text-red-800">{error || 'Case not found'}</p>
            <button
              onClick={() => router.push('/cases')}
              className="mt-2 text-sm text-red-600 hover:text-red-800 underline"
            >
              Back to Cases
            </button>
          </div>
        </main>
      </div>
    );
  }

  const getRiskBadgeClass = (risk: string) => {
    switch (risk.toLowerCase()) {
      case 'low': return 'badge-low';
      case 'medium': return 'badge-medium';
      case 'high': return 'badge-high';
      case 'critical': return 'badge-critical';
      default: return 'badge-medium';
    }
  };

  const getRiskColor = (level: string) => {
    switch (level.toLowerCase()) {
      case 'low': return 'text-green-600';
      case 'medium': return 'text-yellow-600';
      case 'high': return 'text-orange-600';
      case 'critical': return 'text-red-600';
      default: return 'text-gray-600';
    }
  };

  return (
    <div className="flex min-h-screen bg-gray-50">
      <Sidebar />
      
      <main className="ml-64 flex-1 p-8">
        <div className="max-w-7xl mx-auto">
          {/* Header */}
          <div className="mb-6">
            <button
              onClick={() => router.push('/cases')}
              className="text-blue-600 hover:text-blue-800 mb-4 flex items-center"
            >
              ← Back to Cases
            </button>
            <div className="flex justify-between items-start">
              <div>
                <h1 className="text-3xl font-bold text-gray-900">{kycCase.name}</h1>
                <p className="text-gray-600 mt-1">{kycCase.customer_id}</p>
              </div>
              <span className={`badge ${getRiskBadgeClass(kycCase.risk_level)}`}>
                {kycCase.risk_level} Risk
              </span>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Left Column - Customer Info */}
            <div className="lg:col-span-2 space-y-6">
              {/* Customer Profile */}
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h2 className="text-xl font-semibold text-gray-900 mb-4">
                  Customer Profile
                </h2>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <p className="text-sm text-gray-600">Customer Type</p>
                    <p className="font-medium">{kycCase.customer_type}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Age</p>
                    <p className="font-medium">{kycCase.age} years</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Nationality</p>
                    <p className="font-medium">{kycCase.nationality}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Occupation</p>
                    <p className="font-medium">{kycCase.occupation}</p>
                  </div>
                  <div className="col-span-2">
                    <p className="text-sm text-gray-600">Address</p>
                    <p className="font-medium">{kycCase.address}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">PEP Status</p>
                    <p className={`font-medium ${kycCase.pep_status === 'Yes' ? 'text-red-600' : 'text-green-600'}`}>
                      {kycCase.pep_status}
                    </p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Onboarding Date</p>
                    <p className="font-medium">{kycCase.onboarding_date}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Last KYC Date</p>
                    <p className="font-medium">{kycCase.last_kyc_date}</p>
                  </div>
                  <div>
                    <p className="text-sm text-gray-600">Due Date</p>
                    <p className="font-medium text-orange-600">{kycCase.due_date}</p>
                  </div>
                </div>
              </div>

              {/* Risk Information */}
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h2 className="text-xl font-semibold text-gray-900 mb-4">
                  Risk Information
                </h2>
                <div className="space-y-4">
                  <div>
                    <p className="text-sm text-gray-600 mb-2">Risk Score</p>
                    <div className="flex items-center">
                      <div className="flex-1 bg-gray-200 rounded-full h-3">
                        <div
                          className={`h-3 rounded-full ${
                            kycCase.risk_score < 30 ? 'bg-green-500' :
                            kycCase.risk_score < 60 ? 'bg-yellow-500' :
                            kycCase.risk_score < 85 ? 'bg-orange-500' : 'bg-red-500'
                          }`}
                          style={{ width: `${kycCase.risk_score}%` }}
                        ></div>
                      </div>
                      <span className="ml-3 font-bold text-lg">{kycCase.risk_score}/100</span>
                    </div>
                  </div>

                  {kycCase.alerts_history.length > 0 && (
                    <div>
                      <p className="text-sm text-gray-600 mb-2">Alerts</p>
                      <div className="space-y-1">
                        {kycCase.alerts_history.map((alert, idx) => (
                          <div key={idx} className="flex items-center text-sm">
                            <span className="text-red-500 mr-2">⚠️</span>
                            <span>{alert}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}

                  {kycCase.transaction_flags.length > 0 && (
                    <div>
                      <p className="text-sm text-gray-600 mb-2">Transaction Flags</p>
                      <div className="flex flex-wrap gap-2">
                        {kycCase.transaction_flags.map((flag, idx) => (
                          <span key={idx} className="bg-orange-100 text-orange-800 px-3 py-1 rounded-full text-xs">
                            {flag}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>

              {/* Missing Documents */}
              {kycCase.missing_documents.length > 0 && (
                <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                  <h2 className="text-xl font-semibold text-gray-900 mb-4">
                    Missing Documents
                  </h2>
                  <div className="space-y-2">
                    {kycCase.missing_documents.map((doc, idx) => (
                      <div key={idx} className="flex items-center">
                        <span className="text-red-500 mr-2">📄</span>
                        <span>{doc}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Auto-Generated Analyst Notes */}
              {kycCase.auto_generated_notes && (
                <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-lg shadow-sm border border-gray-300 p-6">
                  <h2 className="text-xl font-semibold text-gray-900 mb-4">
                    📝 Auto-Generated Analyst Notes
                  </h2>
                  <pre className="whitespace-pre-wrap font-mono text-xs text-gray-700 bg-white p-4 rounded border border-gray-200">
                    {kycCase.auto_generated_notes}
                  </pre>
                </div>
              )}

              {/* AI Summary with Risk Heatmap */}
              <div className="bg-gradient-to-br from-blue-50 to-indigo-50 rounded-lg shadow-sm border border-blue-200 p-6">
                <div className="flex justify-between items-start mb-4">
                  <h2 className="text-xl font-semibold text-gray-900">
                    🤖 AI Case Summary
                  </h2>
                  <button
                    onClick={generateSummary}
                    disabled={loadingSummary}
                    className="btn btn-primary text-sm"
                  >
                    {loadingSummary ? 'Generating...' : 'Generate Summary'}
                  </button>
                </div>
                {aiSummary && (
                  <div className="space-y-4">
                    <div>
                      <p className="text-gray-700">{aiSummary.summary}</p>
                    </div>
                    <div>
                      <p className="font-semibold text-gray-900 mb-2">Key Points:</p>
                      <ul className="list-disc list-inside space-y-1">
                        {aiSummary.key_points.map((point, idx) => (
                          <li key={idx} className="text-gray-700">{point}</li>
                        ))}
                      </ul>
                    </div>

                    {/* Risk Heatmap */}
                    {aiSummary.risk_heatmap && (
                      <div className="bg-white p-4 rounded-lg border border-blue-300">
                        <p className="font-semibold text-gray-900 mb-3">🔥 Risk Heatmap:</p>
                        <div className="space-y-2">
                          {Object.entries(aiSummary.risk_heatmap.heatmap).map(([category, level]) => (
                            <div key={category} className="flex items-center justify-between">
                              <span className="text-sm text-gray-700">{category}:</span>
                              <span className={`text-sm font-semibold ${getRiskColor(level as string)}`}>
                                {level}
                              </span>
                            </div>
                          ))}
                        </div>
                        <div className="mt-3 p-3 bg-gray-50 rounded text-xs font-mono whitespace-pre">
                          {aiSummary.risk_heatmap.visual}
                        </div>
                      </div>
                    )}

                    {/* Policy Clarifications */}
                    {aiSummary.policy_clarifications && aiSummary.policy_clarifications.length > 0 && (
                      <div className="bg-white p-4 rounded-lg border border-blue-300">
                        <p className="font-semibold text-gray-900 mb-3">📋 Policy Clarifications:</p>
                        <div className="space-y-3">
                          {aiSummary.policy_clarifications.map((policy, idx) => (
                            <div key={idx} className="border-l-4 border-blue-500 pl-3">
                              <p className="font-semibold text-sm text-gray-900">{policy.policy_title}</p>
                              <p className="text-xs text-gray-600 mt-1">Trigger: {policy.trigger}</p>
                              <div className="mt-2 space-y-2">
                                <div className="bg-green-50 p-2 rounded">
                                  <p className="text-xs font-semibold text-green-800">Simple Explanation:</p>
                                  <p className="text-xs text-green-700 mt-1">{policy.explain_like_5}</p>
                                </div>
                                <div className="bg-blue-50 p-2 rounded">
                                  <p className="text-xs font-semibold text-blue-800">Compliance:</p>
                                  <p className="text-xs text-blue-700 mt-1">{policy.compliance_explanation}</p>
                                </div>
                                <p className="text-xs text-gray-600">
                                  <span className="font-semibold">Threshold:</span> {policy.threshold}
                                </p>
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                )}
              </div>

              {/* AI Risk Assessment with Consistency Check */}
              <div className="bg-gradient-to-br from-purple-50 to-pink-50 rounded-lg shadow-sm border border-purple-200 p-6">
                <div className="flex justify-between items-start mb-4">
                  <h2 className="text-xl font-semibold text-gray-900">
                    🎯 AI Risk Assessment
                  </h2>
                  <button
                    onClick={generateRiskAssessment}
                    disabled={loadingRisk}
                    className="btn btn-primary text-sm"
                  >
                    {loadingRisk ? 'Analyzing...' : 'Analyze Risk'}
                  </button>
                </div>
                {aiRisk && (
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <span className="text-gray-700">Suggested Risk Level:</span>
                      <span className={`badge ${getRiskBadgeClass(aiRisk.suggested_risk_level)}`}>
                        {aiRisk.suggested_risk_level}
                      </span>
                    </div>
                    <div className="flex items-center justify-between">
                      <span className="text-gray-700">AI Risk Score:</span>
                      <span className="font-bold">{aiRisk.risk_score}/100</span>
                    </div>
                    <div>
                      <p className="font-semibold text-gray-900 mb-2">Reasoning:</p>
                      <p className="text-gray-700">{aiRisk.reasoning}</p>
                    </div>
                    <div>
                      <p className="font-semibold text-gray-900 mb-2">Key Factors:</p>
                      <ul className="list-disc list-inside space-y-1">
                        {aiRisk.key_factors.map((factor, idx) => (
                          <li key={idx} className="text-gray-700">{factor}</li>
                        ))}
                      </ul>
                    </div>

                    {/* Consistency Check */}
                    {aiRisk.consistency_check && (
                      <div className={`p-4 rounded-lg border-2 ${
                        aiRisk.consistency_check.is_consistent 
                          ? 'bg-green-50 border-green-300' 
                          : 'bg-yellow-50 border-yellow-300'
                      }`}>
                        <p className="font-semibold text-gray-900 mb-2">
                          ✓ Consistency Check:
                        </p>
                        <p className={`text-sm font-medium mb-2 ${
                          aiRisk.consistency_check.is_consistent ? 'text-green-700' : 'text-yellow-700'
                        }`}>
                          {aiRisk.consistency_check.recommendation}
                        </p>
                        
                        {aiRisk.consistency_check.issues.length > 0 && (
                          <div className="mt-2">
                            <p className="text-xs font-semibold text-red-700">Issues:</p>
                            <ul className="list-disc list-inside text-xs text-red-600 mt-1">
                              {aiRisk.consistency_check.issues.map((issue, idx) => (
                                <li key={idx}>{issue}</li>
                              ))}
                            </ul>
                          </div>
                        )}
                        
                        {aiRisk.consistency_check.warnings.length > 0 && (
                          <div className="mt-2">
                            <p className="text-xs font-semibold text-yellow-700">Warnings:</p>
                            <ul className="list-disc list-inside text-xs text-yellow-600 mt-1">
                              {aiRisk.consistency_check.warnings.map((warning, idx) => (
                                <li key={idx}>{warning}</li>
                              ))}
                            </ul>
                          </div>
                        )}
                      </div>
                    )}
                  </div>
                )}
              </div>

              {/* AI Customer Email with Missing Data Detection */}
              <div className="bg-gradient-to-br from-green-50 to-teal-50 rounded-lg shadow-sm border border-green-200 p-6">
                <div className="flex justify-between items-start mb-4">
                  <h2 className="text-xl font-semibold text-gray-900">
                    ✉️ AI Customer Email
                  </h2>
                  <button
                    onClick={generateEmail}
                    disabled={loadingEmail}
                    className="btn btn-primary text-sm"
                  >
                    {loadingEmail ? 'Generating...' : 'Generate Email'}
                  </button>
                </div>
                {aiEmail && (
                  <div className="space-y-4">
                    {/* Missing Data Detection */}
                    {aiEmail.missing_data_detected && aiEmail.missing_data_detected.missing_count > 0 && (
                      <div className="bg-white p-4 rounded-lg border border-green-300">
                        <p className="font-semibold text-gray-900 mb-3">
                          📋 Missing Data Detected ({aiEmail.missing_data_detected.missing_count} items):
                        </p>
                        <div className="space-y-2">
                          {aiEmail.missing_data_detected.missing_items.map((item, idx) => (
                            <div key={idx} className="border-l-4 border-orange-400 pl-3 py-1">
                              <p className="text-sm font-semibold text-gray-900">{item.item}</p>
                              <p className="text-xs text-gray-600">{item.reason}</p>
                              <span className={`text-xs font-medium ${
                                item.urgency === 'Critical' ? 'text-red-600' :
                                item.urgency === 'High' ? 'text-orange-600' :
                                'text-yellow-600'
                              }`}>
                                Urgency: {item.urgency}
                              </span>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    {/* Email Content */}
                    <div className="bg-white p-4 rounded border border-gray-200">
                      <pre className="whitespace-pre-wrap font-sans text-sm text-gray-700">
                        {aiEmail.email}
                      </pre>
                    </div>
                  </div>
                )}
              </div>
            </div>

            {/* Right Column - Actions */}
            <div className="space-y-6">
              {/* Analyst Actions */}
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 sticky top-6">
                <h2 className="text-xl font-semibold text-gray-900 mb-4">
                  Analyst Review
                </h2>
                
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Final Risk Level
                    </label>
                    <select
                      value={finalRiskLevel}
                      onChange={(e) => setFinalRiskLevel(e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                    >
                      <option value="Low">Low</option>
                      <option value="Medium">Medium</option>
                      <option value="High">High</option>
                      <option value="Critical">Critical</option>
                    </select>
                  </div>

                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Analyst Notes
                    </label>
                    <textarea
                      value={analystNotes}
                      onChange={(e) => setAnalystNotes(e.target.value)}
                      rows={6}
                      placeholder="Add your review notes..."
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
                    />
                  </div>

                  <div className="pt-4 border-t border-gray-200 space-y-3">
                    <button
                      onClick={() => completeCase(true)}
                      className="w-full btn btn-success"
                    >
                      ✅ Approve Case
                    </button>
                    <button
                      onClick={() => completeCase(false)}
                      className="w-full btn btn-danger"
                    >
                      ❌ Reject Case
                    </button>
                  </div>
                </div>
              </div>

              {/* Case Info */}
              <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
                <h3 className="font-semibold text-gray-900 mb-3">Case Information</h3>
                <div className="space-y-2 text-sm">
                  <div className="flex justify-between">
                    <span className="text-gray-600">Status:</span>
                    <span className="font-medium">{kycCase.case_status}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Priority:</span>
                    <span className="font-medium">{kycCase.case_priority}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Assigned To:</span>
                    <span className="font-medium">{kycCase.assigned_analyst}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Account Balance:</span>
                    <span className="font-medium">${kycCase.account_balance.toLocaleString()}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Monthly Txns:</span>
                    <span className="font-medium">{kycCase.monthly_transactions}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}
