for(let i = 1;i <= 10;i++){
    let item = document.createElement('h2');
    item.innerText = `Элемент №${i} создан на JS`;
    item.style.color = 'blue';
    item.style.textDecoration = 'underline';
    document.querySelector('#test').append(item);
}

