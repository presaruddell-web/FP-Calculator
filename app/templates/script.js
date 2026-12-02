document.addEventListener("DOMContentLoaded", () => {

    const sel1 = document.getElementById("sel-1");
    const sel2 = document.getElementById("sel-2");
    const in1 = document.getElementById("in-1");
    const in2 = document.getElementById("in-2");
    const op = document.getElementById("op-sel");
    const calcButton = document.getElementById("calc-btn");

    const errMsg = document.getElementById("err-msg");
    const semRes = document.getElementById("sem-result");
    const floatRes = document.getElementById("fp-result");
    const hexRes = document.getElementById("hex-result");

    function toggleIn(){
        const isNone = sel2.value === "None";
        in2.disabled = isNone;
        op.disabled = isNone;
        if(isNone){in2.value = ""};
    }

    toggleIn();

    sel2.addEventListener("change", toggleIn);

    calcButton.addEventListener("click", calculate);

});
