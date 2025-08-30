import React from 'react';
import { X } from 'lucide-react';

const JoiasModal = ({ isOpen, onClose, joias }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg p-6 w-full max-w-4xl max-h-[80vh] overflow-y-auto">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-2xl font-bold text-gray-800">💎 Joias</h2>
          <button
            onClick={onClose}
            className="text-gray-500 hover:text-gray-700"
          >
            <X size={24} />
          </button>
        </div>
        
        <div className="mb-4 p-4 bg-purple-50 rounded-lg">
          <p className="text-lg font-semibold text-purple-800">
            Total de joias: {joias?.length || 0}
          </p>
        </div>
        
        <div className="grid gap-4">
          {joias && joias.length > 0 ? (
            joias.map((joia, index) => (
              <div key={joia.id || index} className="bg-gray-50 p-4 rounded-lg border">
                <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                  <div>
                    <label className="text-sm font-medium text-gray-600">Nome:</label>
                    <p className="text-lg font-semibold text-gray-800">{joia.nome}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-gray-600">Tipo:</label>
                    <p className="text-gray-800">{joia.tipo || 'Não informado'}</p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-gray-600">Preço:</label>
                    <p className="text-green-600 font-semibold">
                      {joia.preco ? `R$ ${parseFloat(joia.preco).toLocaleString('pt-BR', { minimumFractionDigits: 2 })}` : 'Não informado'}
                    </p>
                  </div>
                  <div>
                    <label className="text-sm font-medium text-gray-600">Status:</label>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                      joia.status === 'disponivel' 
                        ? 'bg-green-100 text-green-800' 
                        : joia.status === 'vendido'
                        ? 'bg-red-100 text-red-800'
                        : 'bg-yellow-100 text-yellow-800'
                    }`}>
                      {joia.status || 'Disponível'}
                    </span>
                  </div>
                </div>
              </div>
            ))
          ) : (
            <div className="text-center py-8 text-gray-500">
              Nenhuma joia encontrada
            </div>
          )}
        </div>
        
        <div className="mt-6 flex justify-end">
          <button
            onClick={onClose}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            Fechar
          </button>
        </div>
      </div>
    </div>
  );
};

export default JoiasModal;

