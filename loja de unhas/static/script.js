function cadastrar(){

const nome = document.getElementById("nome").value
const email = document.getElementById("email").value
const telefone = document.getElementById("telefone").value
const senha = document.getElementById("senha").value

fetch("/cadastro",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
nome,
email,
telefone,
senha
})
})
.then(res=>res.json())
.then(data=>{
alert(data.mensagem)
window.location.href = "/produtos"
})

}

function adicionarCarrinho(id, nome, preco){

fetch("/adicionar",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
id,
nome,
preco
})
})
.then(res=>res.json())
.then(data=>{
alert("Adicionado ao carrinho 🛒")
atualizarContador()
})

}

function atualizarContador(){
fetch("/contador")
.then(res=>res.json())
.then(data=>{
const el = document.getElementById("contador")
if(el){
el.innerText = data.quantidade
}
})
}

// 🔹 remover
function removerItem(id){
fetch("/remover", {
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({id})
})
.then(()=>location.reload())
}

// 🔹 alterar quantidade
function alterarQtd(id, quantidade){

if(quantidade < 1){
removerItem(id)
return
}

fetch("/atualizar_quantidade", {
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({id, quantidade})
})
.then(()=>window.location.href="/carrinho")
}

// 🔹 ir pagamento
function irPagamento(){
window.location.href = "/pagamento"
}

window.onload = function(){
atualizarContador()
}